"""Long troubleshooting videos for the Reddy Linux channel (up to 8 minutes, no voice, low background music).

A guide = a title, chapters, and steps. Every step is one command, what it prints, and one or two sentences on what it means, so a viewer who
is stuck can follow along on their own cluster or server. Output lines may start with a marker: "!" red (the problem), "~" amber (a warning),
"+" green (fixed). Keep commands under 56 characters, output lines under 50, the explanation under 190 characters.

`scene` is the hook of a card in tech_bank that has an animated diagram (tech_diagram.SCENES), or a key of LONG_SCENES below."""
from __future__ import annotations

GUIDES: dict[str, dict] = {}


def guide(key: str, **kw) -> None:
    GUIDES[key] = kw


def S(cmd, out, say):
    return dict(cmd=cmd, out=list(out), say=say)


guide(
    "kubernetes-pod-errors",
    category="Kubernetes",
    accent=(80, 140, 255),
    title="Kubernetes Pod Not Starting? Fix CrashLoopBackOff, Pending, ImagePullBackOff and OOMKilled",
    headline=["Kubernetes pod", "not starting?"],
    sub="Fix the 4 most common pod errors, step by step",
    shell="reddy@linux: ~/fix-kubernetes-pods",
    chapters=[
        dict(name="Start here: read what Kubernetes tells you", short="Start here", scene="LONG: start here", steps=[
            S("kubectl get pods -n my-app",
              ["NAME            READY  STATUS", "web-7d9c-x2kqp  0/1    !CrashLoopBackOff"],
              "STATUS is the first clue. READY 0/1 means the container is not serving traffic yet. Note the pod name, you need it for every command."),
            S("kubectl describe pod web-7d9c-x2kqp -n my-app",
              ["State:       Waiting", "  Reason:     !CrashLoopBackOff", "Last State:  Terminated", "  Exit Code:  !1"],
              "Scroll to State and Last State. The reason and the exit code usually name the problem before you read a single log line."),
            S("kubectl get events -n my-app --sort-by=.lastTimestamp",
              ["~Warning  BackOff", "  Back-off restarting failed container", "~Warning  FailedScheduling", "  0/3 nodes are available"],
              "Events show scheduling, image and probe problems that logs cannot show. When a pod never started, events are the only place to look."),
        ]),
        dict(name="CrashLoopBackOff: the container keeps dying", short="CrashLoopBackOff", scene="Pod in CrashLoopBackOff? Do this", steps=[
            S("kubectl logs web-7d9c-x2kqp --previous",
              ["!Error: DATABASE_URL is not set", "!    at connect (db.js:12)", "~npm ERR! code ELIFECYCLE"],
              "CrashLoopBackOff means the container starts, exits and is restarted with a longer wait each time, up to 5 minutes. --previous reads the crashed run, not the new one."),
            S("kubectl describe pod web-7d9c-x2kqp | grep -A3 'Last State'",
              ["Last State:  Terminated", "  Reason:     Error", "  Exit Code:  !1"],
              "Exit code 1 is an application error. 137 means the container was killed, usually out of memory. 143 is a normal stop signal."),
            S("kubectl get pod web-7d9c-x2kqp -o yaml | grep -A5 liveness",
              ["livenessProbe:", "  httpGet: {path: /healthz, port: 8080}", "  !initialDelaySeconds: 1"],
              "A liveness probe that starts too early kills a slow app again and again. Raise initialDelaySeconds or add a startupProbe for slow starts."),
            S("kubectl get cm,secret -n my-app",
              ["NAME                 DATA  AGE", "configmap/web-config  3     2d", "~secret/web-secret    0     2d"],
              "A missing environment variable, a wrong ConfigMap name or an empty Secret is a very common cause. Check the names and the namespace."),
            S("kubectl rollout restart deployment/web -n my-app",
              ["+deployment.apps/web restarted"],
              "After you fix the cause, restart the rollout. Do not delete pods one by one and hope. Then watch with kubectl get pods -w."),
        ]),
        dict(name="Pending: no node wants the pod", short="Pending", scene="Pod stuck in Pending? Check this", steps=[
            S("kubectl describe pod web-7d9c-x2kqp | grep -A4 Events",
              ["Events:", "~Warning FailedScheduling", "!0/3 nodes: 3 Insufficient memory"],
              "Pending means the scheduler has not found a node. The pod never started, so there are no logs. The FailedScheduling event gives the reason in plain words."),
            S("kubectl top nodes",
              ["NAME     CPU%   MEMORY%", "node-1   45%    !92%", "node-2   38%    !90%"],
              "Insufficient cpu or memory: lower the pod requests to what it really uses, or add a node. Requests, not limits, decide where a pod fits."),
            S("kubectl describe nodes | grep -A2 Taints",
              ["Taints:  ~dedicated=gpu:NoSchedule"],
              "A taint repels pods that do not tolerate it. Add a matching toleration to the pod, or schedule it on another node pool."),
            S("kubectl get pvc -n my-app",
              ["NAME      STATUS    STORAGECLASS", "data-web  !Pending  premium-ssd"],
              "A PersistentVolumeClaim stuck in Pending keeps the pod Pending too. Check that the StorageClass exists and that a volume can be created in the node zone."),
            S("kubectl get pod web-7d9c-x2kqp -o yaml | grep -A2 nodeSel",
              ["nodeSelector:", "  !disktype: ssd"],
              "A nodeSelector or affinity that no node matches also leaves the pod Pending. Compare it with kubectl get nodes --show-labels."),
        ]),
        dict(name="ImagePullBackOff: the image cannot be pulled", short="ImagePullBackOff", scene="ImagePullBackOff? Three causes", steps=[
            S("kubectl describe pod web-7d9c-x2kqp | grep -A3 Events",
              ["Events:", "~Warning  Failed  Failed to pull image", "!  \"myrepo/web:v2\": not found"],
              "Read the event first. It says whether the image was not found, access was denied or the registry could not be reached. Each one has a different fix."),
            S("docker manifest inspect myrepo/web:v2",
              ["!no such manifest: myrepo/web:v2"],
              "A typo in the name or tag is the most common cause. Check that the exact tag exists in the registry, including upper and lower case."),
            S("kubectl get secret regcred -n my-app",
              ["!Error from server (NotFound): secrets", "!\"regcred\" not found"],
              "Private registry: create a docker-registry secret and reference it under imagePullSecrets in the pod spec. Secrets belong to one namespace only."),
            S("kubectl run t --rm -it --image=busybox -- nslookup REG",
              ["!** server can't find REG: NXDOMAIN"],
              "If the node cannot resolve or reach the registry, check DNS, the proxy and the firewall rules from the cluster side, not from your laptop."),
            S("kubectl set image deployment/web web=myrepo/web:v2.1",
              ["+deployment.apps/web image updated"],
              "Use a fixed version tag, not latest. Then every deploy pulls exactly the image you tested, and a rollback is one command."),
        ]),
        dict(name="OOMKilled: out of memory, exit code 137", short="OOMKilled", scene="Fix: OOMKilled, exit code 137", steps=[
            S("kubectl describe pod web-7d9c-x2kqp | grep -A3 'Last State'",
              ["Last State:  Terminated", "  Reason:     !OOMKilled", "  Exit Code:  !137"],
              "OOMKilled means the container went over its memory limit and the kernel killed it. Exit code 137 confirms it."),
            S("kubectl top pod web-7d9c-x2kqp --containers",
              ["POD            NAME  CPU    MEMORY", "web-7d9c-x2kqp  web   410m   !498Mi"],
              "Compare real usage with the limit. If usage sits close to the limit, the limit is too low or the application leaks memory over time."),
            S("kubectl set resources deployment/web --limits=memory=1Gi",
              ["+deployment.apps/web resource updated"],
              "Set the request from normal usage and the limit with headroom above the peak. Raising the limit hides a leak, so keep watching the graph."),
            S("NODE_OPTIONS=--max-old-space-size=768",
              ["# container limit 1Gi, heap capped at 768 MB", "+# the runtime stays below the limit"],
              "Runtimes must know the limit too. Cap the Java heap or the Node old space below the container limit, or they grow past it and get killed."),
        ]),
    ],
    recap=[("Start here", "get pods, describe, events"), ("CrashLoopBackOff", "logs --previous, exit code, probes"),
           ("Pending", "FailedScheduling, requests, taints, PVC"), ("ImagePullBackOff", "tag, pull secret, DNS"),
           ("OOMKilled", "usage, requests, limits, heap")],
    ask="Which error did you hit? Comment the exact message and it will be covered next.",
    commands=["kubectl get pods -n NAMESPACE", "kubectl describe pod POD -n NAMESPACE", "kubectl get events -n NAMESPACE --sort-by=.lastTimestamp",
              "kubectl logs POD --previous", "kubectl top nodes", "kubectl top pod POD --containers"],
    tags=["kubernetes", "kubernetes troubleshooting", "crashloopbackoff", "imagepullbackoff", "oomkilled", "pod pending", "kubectl", "kubernetes errors",
          "kubernetes tutorial", "devops", "kubernetes for beginners", "fix kubernetes pod", "exit code 137", "reddy linux", "sre"],
)
