"""Data for the animated concept diagrams (see tech_diagram.make_scene). One entry per card hook; the three phases match the card's three
points, so the caption under the picture and the picture always say the same thing.

Colour language on every card: green = works, red = fails or blocked, amber = waiting or a warning, blue = normal traffic.
Columns x = 150 / 480 / 810, rows y = 700 / 780 / 980."""
from __future__ import annotations

from mahanavi.video.tech_diagram import E, N

L, M, R = 160, 490, 820
SPECS: dict[str, dict] = {}


def card(hook, nodes, edges, cmd=None, note=None):
    SPECS[hook] = dict(nodes=nodes, edges=edges, cmd=cmd or [None] * 3, note=note or [None] * 3)


card("Pod in CrashLoopBackOff? Do this",
     [N("c", "Container", L, 800, st={0: ("R", "CRASHED", "x"), 1: ("R", "CRASHED", "x"), 2: ("R", "KILLED", "x")}),
      N("k", "kubelet", M, 800, st={0: ("A", "restarts it"), 1: ("A", "restarts it"), 2: ("A", "restarts it")}),
      N("l", "Last run's\nlogs", R, 800, st={0: ("B", "read these first")}),
      N("d", "Exit code\n137", R, 800, st={1: ("R", "OOMKilled")}),
      N("p", "Liveness\nprobe", M, 940, st={2: ("A", "too strict")})],
     [E("c", "k", {0: "R", 1: "R", 2: "R"}, off=-20), E("k", "c", {0: "A", 1: "A", 2: "A"}, off=-20),
      E("c", "l", {0: "B"}, off=0), E("c", "d", {1: "R"}), E("p", "c", {2: "x"})],
     cmd=["kubectl logs POD --previous", "kubectl describe pod POD", "relax the liveness probe"])

card("Pod stuck in Pending? Check this",
     [N("p", "Pod", L, 800, st={0: ("A", "PENDING"), 1: ("A", "PENDING"), 2: ("A", "PENDING")}),
      N("s", "Scheduler", M, 800),
      N("a", "Node A", R, 660, st={1: ("R", "cpu is full"), 2: ("A", "tainted")}),
      N("b", "Node B", R, 860, st={1: ("R", "memory is full"), 2: ("A", "selector no match")}),
      N("e", "Events", M, 940, st={0: ("B", "the reason is here")}),
      N("v", "PVC", L, 940, st={2: ("R", "unbound")})],
     [E("p", "s", {0: "A", 1: "A", 2: "A"}), E("s", "a", {1: "x", 2: "x"}), E("s", "b", {1: "x", 2: "x"}),
      E("p", "e", {0: "B"}), E("v", "p", {2: "x"})],
     cmd=["kubectl describe pod POD", None, None])

card("Requests vs limits in one minute",
     [N("s", "Scheduler", L, 800, st={0: ("B", "reads requests")}),
      N("n", "Node", R, 800, st={0: ("G", "has room: 250m")}),
      N("p", "Pod", M, 800, w=260, h=130, st={0: ("G", "requests 250m"), 1: ("A", "limit 500m", ("bar", 1.0, "A")),
                                                  2: ("R", "limit 512Mi", ("bar", 1.0, "R"))})],
     [E("s", "p", {0: "B"}), E("p", "n", {0: "G"})],
     cmd=["requests: where it is placed", "cpu limit: slowed down", "memory limit: OOMKilled"],
     note=[("Requests decide the node", "B"), ("CPU over the limit is throttled", "A"), ("Memory over the limit is killed", "R")])

card("ImagePullBackOff? Three causes",
     [N("n", "Node", L, 800, st={0: ("A", "wants image"), 1: ("A", "wants image"), 2: ("A", "wants image")}),
      N("r", "Registry", R, 800, st={0: ("R", "no such tag"), 1: ("R", "login needed"), 2: ("R", "cannot reach")}),
      N("k", "pull secret", M, 940, st={1: ("A", "missing")})],
     [E("n", "r", {0: "x", 1: "x", 2: "x"}), E("k", "n", {1: "x"})],
     cmd=["fix the image name or tag", "add an imagePullSecret", "test DNS and network"])

card("Roll back a bad deploy fast",
     [N("a", "v1", L, 800, st={0: ("G", "old"), 1: ("G", "old"), 2: ("G", "old")}),
      N("b", "v2", M, 800, st={0: ("G", "worked"), 1: ("G", "LIVE again"), 2: ("G", "LIVE", ("bar", 1.0, "G"))}),
      N("c", "v3 (bad)", R, 800, st={0: ("R", "broken"), 1: ("R", "", "x"), 2: ("R", "", "x")})],
     [E("a", "b", {0: "G"}), E("b", "c", {0: "G"}), E("c", "b", {1: "A"}, off=-24)],
     cmd=["kubectl rollout history deploy/app", "kubectl rollout undo deploy/app", "kubectl rollout status deploy/app"])

card("Autoscale a deployment",
     [N("u", "Users", L, 660),
      N("p", ["Pods x2", "Pods x5", "Pods x5"], M, 660, h=120, st={0: ("R", "CPU 90%", ("bar", 0.9, "R")), 1: ("G", "CPU 60%", ("bar", 0.6, "G")),
                                                            2: ("G", "CPU 60%", ("bar", 0.6, "G"))}),
      N("h", "HPA", M, 940, st={0: ("A", "above 70%"), 1: ("B", "% of requests"), 2: ("B", "needs metrics")}),
      N("q", "requests\n250m", L, 940, st={1: ("A", "must be set")}),
      N("m", "metrics-\nserver", R, 940, st={2: ("G", "must be installed")})],
     [E("u", "p", {0: "B", 1: "B", 2: "B"}), E("p", "h", {0: "R"}, off=-22), E("h", "p", {0: "G"}, off=-22),
      E("q", "h", {1: "A"}), E("m", "h", {2: "G"})],
     cmd=["kubectl autoscale deploy web", "needs cpu requests on pods", "install metrics-server"])

card("Fix: no space left on device",
     [N("i", "Images", L, 660, st={0: ("B", "old layers"), 1: ("G", "pruned", "tick")}),
      N("c", "Containers", M, 660, st={0: ("B", "stopped ones"), 1: ("G", "pruned", "tick")}),
      N("g", "Logs", R, 660, st={0: ("R", "huge"), 1: ("R", "huge"), 2: ("G", "max-size 10m")}),
      N("d", "Disk", M, 960, w=300, h=120, st={0: ("R", "FULL", ("bar", 1.0, "R")), 1: ("A", "half full", ("bar", 0.5, "A")),
                                              2: ("G", "stays small", ("bar", 0.3, "G"))})],
     [E("i", "d", {0: "B", 1: "."}), E("c", "d", {0: "B", 1: "."}), E("g", "d", {0: "R", 1: "R", 2: "G"})],
     cmd=["docker system df", "docker system prune -af", "set the log max-size"])

card("Fix: refusing to merge unrelated histories",
     [N("a", "Local repo", L, 800, st={0: ("A", "own first commit"), 1: ("A", ""), 2: ("A", "git init")}),
      N("b", "Remote repo", R, 800, st={0: ("A", "own first commit"), 1: ("A", ""), 2: ("A", "already exists")}),
      N("m", "Merged", M, 800, st={1: ("G", "read the diff", "tick")})],
     [E("a", "b", {0: "x", 2: "x"}), E("a", "m", {1: "G"}), E("b", "m", {1: "G"})],
     cmd=["no shared first commit", "--allow-unrelated-histories", "git init beside a remote"])

card("Fix: Permission denied (publickey)",
     [N("p", "Your PC", L, 800, st={0: ("B", "offers a key"), 1: ("G", "key loaded"), 2: ("B", "offers a key")}),
      N("s", "Server", R, 800, st={0: ("A", "checks the key"), 1: ("A", "checks the key"), 2: ("R", "ignores the key")}),
      N("g", "ssh-agent", L, 940, st={1: ("G", "has the key", "tick")}),
      N("f", "authorized\nkeys", R, 940, st={2: ("R", "perm 644: too open")})],
     [E("p", "s", {0: "B", 1: "B", 2: "x"}), E("g", "p", {1: "G"}), E("f", "s", {2: "A"})],
     cmd=["ssh -vvv user@host", "ssh-add -l", "chmod 600 ~/.ssh/authorized_keys"])

card("Fix: Error acquiring the state lock",
     [N("a", "Your apply", L, 660, st={0: ("A", "waiting"), 1: ("G", "runs"), 2: ("A", "waiting")}),
      N("b", "Crashed run", L, 940, st={0: ("R", "holds the lock"), 1: ("R", "", "x"), 2: ("R", "killed by timeout", "x")}),
      N("k", "State lock", M, 800, st={0: ("R", "LOCKED"), 1: ("G", "free"), 2: ("A", "")}),
      N("s", "State file", R, 800, st={0: ("B", ""), 1: ("B", ""), 2: ("B", "")}),
      N("t", "Pipeline\ntimeout", M, 940, st={2: ("A", "fix this")})],
     [E("b", "k", {0: "R"}), E("a", "k", {0: "x", 1: "G"}), E("k", "s", {1: "G"}), E("t", "b", {2: "A"})],
     cmd=["lock held by a dead run", "terraform force-unlock LOCK_ID", "fix the pipeline timeout"],
     note=[None, ("only if nothing is applying", "A"), None])

card("Fix: OOMKilled, exit code 137",
     [N("k", "kubelet", L, 800, st={0: ("R", "kills it")}),
      N("c", "Container", M, 800, w=260, h=130, st={0: ("R", "OOMKilled 137", ("bar", 1.0, "R")), 1: ("A", "480 of 512Mi", ("bar", 0.94, "A")),
                                                      2: ("G", "limit 1Gi", ("bar", 0.5, "G"))}),
      N("l", "Memory\nlimit", R, 800, st={0: ("B", "512Mi"), 1: ("B", "512Mi"), 2: ("G", "raised to 1Gi")}),
      N("k2", "Find the\nleak", M, 940, st={2: ("A", "then fix it")})],
     [E("k", "c", {0: "R"}), E("l", "c", {0: "B", 1: "B", 2: "G"}), E("k2", "c", {2: "A"})],
     cmd=["kubectl describe pod POD", "kubectl top pod POD", "raise limit, hunt the leak"])

card("Fix: Unable to connect to the server",
     [N("k", "kubectl", L, 800), N("x", "Context", M, 800, st={0: ("R", "wrong cluster"), 1: ("A", "old credentials"), 2: ("A", "private cluster")}),
      N("c", "Cluster", R, 800, st={0: ("A", ""), 1: ("A", ""), 2: ("A", "")}),
      N("r", "refresh\ncredentials", M, 940, st={1: ("G", "refreshed", "tick")}),
      N("v", "VPN", M, 940, st={2: ("G", "network path", "tick")})],
     [E("k", "x", {0: "B", 1: "B", 2: "B"}), E("x", "c", {0: "x", 1: "x", 2: "x"}), E("r", "x", {1: "G"}), E("v", "c", {2: "G"})],
     cmd=["kubectl config current-context", "az aks get-credentials -g RG -n NAME", "connect the VPN first"])

card("Fix: x509 certificate has expired",
     [N("c", "Client", L, 800, st={0: ("A", ""), 1: ("R", "clock says 2031"), 2: ("G", "trusts it", "tick")}),
      N("s", "Server\ncertificate", R, 800, st={0: ("R", "expired", "x"), 1: ("G", "still valid"), 2: ("G", "renewed", "tick")}),
      N("m", "cert-manager", M, 940, st={2: ("G", "renews early")})],
     [E("c", "s", {0: "x", 1: "x", 2: "G"}), E("m", "s", {2: "G"})],
     cmd=["openssl x509 -noout -enddate", "timedatectl status", "automate renewal, alert at 30 days"])

card("Fix: Resource not accessible by integration",
     [N("j", ["Job", "Job", "Release job"], L, 660, st={0: ("A", "wants to write"), 1: ("G", "can write"), 2: ("G", "contents: write")}),
      N("j2", "Test job", L, 960, st={2: ("B", "read only")}),
      N("t", "GitHub token", M, 800, st={0: ("R", "read-only"), 1: ("G", "write granted"), 2: ("G", "least privilege")}),
      N("r", "Repository", R, 800, st={0: ("A", ""), 1: ("G", ""), 2: ("G", "")})],
     [E("j", "t", {0: "B", 1: "B", 2: "B"}), E("t", "r", {0: "x", 1: "G", 2: "G"}), E("j2", "t", {2: "B"})],
     cmd=["token is read-only by default", "permissions: contents: write", "set it per job"])

card("Fix: Too many open files",
     [N("f", "Files and\nsockets", L, 800, st={0: ("B", "thousands"), 1: ("B", "thousands"), 2: ("B", "fixed leak")}),
      N("p", "Process", M, 800, w=260, h=130, st={0: ("R", "limit 1024", ("bar", 1.0, "R")), 1: ("A", "1024 of 1024", ("bar", 1.0, "A")),
                                                     2: ("G", "limit 65535", ("bar", 0.2, "G"))}),
      N("u", "systemd unit\nLimitNOFILE", R, 800, st={2: ("G", "raised", "tick")})],
     [E("f", "p", {0: "R", 1: "R", 2: "G"}), E("u", "p", {2: "G"})],
     cmd=["ulimit -n", "lsof -p PID | wc -l", "LimitNOFILE=65535"])

card("Fix: not authorized to perform an action",
     [N("m", "You", L, 800, st={0: ("A", "which role?"), 1: ("B", "who am I?"), 2: ("A", "")}),
      N("p", "IAM policy", M, 800, st={0: ("G", "allows it"), 1: ("G", "allows it"), 2: ("G", "allows it")}),
      N("a", "AWS action", R, 800, st={0: ("R", "AccessDenied"), 1: ("R", "AccessDenied"), 2: ("R", "AccessDenied")}),
      N("s", "SCP or\nboundary", M, 940, st={2: ("R", "denies it", "x")})],
     [E("m", "p", {0: "B", 1: "B", 2: "B"}), E("p", "a", {0: "x", 1: "x", 2: "x"}), E("s", "p", {2: "R"})],
     cmd=["read the denied action", "aws sts get-caller-identity", "check SCPs and boundaries"])

card("Fix: 502 Bad Gateway behind nginx",
     [N("u", "Users", L, 800), N("n", "nginx", M, 800, st={0: ("R", "502"), 1: ("R", "502"), 2: ("R", "502")}),
      N("a", "App", R, 800, st={0: ("R", "bad reply"), 1: ("R", "no answer"), 2: ("R", "")}),
      N("t", "curl direct", M, 940, st={1: ("B", "skip nginx")}),
      N("c1", "wrong\naddress", L, 940, st={2: ("A", "")}), N("c2", "app\ncrashed", M, 940, st={2: ("A", "")}),
      N("c3", "timeout", R, 940, st={2: ("A", "")})],
     [E("u", "n", {0: "B", 1: "B", 2: "B"}), E("n", "a", {0: "x", 1: "x", 2: "x"}), E("t", "a", {1: "x"}),
      E("c1", "n", {2: "A"}), E("c2", "a", {2: "A"}), E("c3", "a", {2: "A"})],
     cmd=["curl -i localhost:8080/health", "test the app, not nginx", "tail -f /var/log/nginx/error.log"])

card("Fix: AuthorizationFailed on a resource",
     [N("i", "Identity", L, 800, st={0: ("A", "you"), 1: ("A", "you"), 2: ("A", "you")}),
      N("r", ["Role", "Role", "Role at the\nresource group"], M, 800, st={0: ("R", "none here"), 1: ("A", "wait a few min", "spin"), 2: ("G", "smallest scope", "tick")}),
      N("z", "Resource", R, 800, st={0: ("R", "denied"), 1: ("R", "denied"), 2: ("G", "allowed")})],
     [E("i", "r", {0: "B", 1: "B", 2: "B"}), E("r", "z", {0: "x", 1: "x", 2: "G"})],
     cmd=["az role assignment list --assignee ME", "assignments take minutes", "assign at the smallest scope"])

card("Switch namespace in one line",
     [N("k", "kubectl", L, 800), N("c", "Context", M, 800, st={1: ("A", "prod-cluster")}),
      N("d", "dev", R, 660, st={0: ("G", "now the default"), 1: ("B", ""), 2: ("B", "")}),
      N("p", "prod", R, 860, st={0: ("B", ""), 1: ("B", ""), 2: ("R", "wrong one!", "x")})],
     [E("k", "d", {0: "G"}), E("k", "c", {1: "B"}), E("k", "p", {2: "R"})],
     cmd=["set-context --current --namespace=dev", "kubectl config get-contexts", "check before every apply"])

card("Multi-stage builds cut image size",
     [N("s", "Source\ncode", L, 800), N("b", "Build stage", M, 800, st={0: ("A", "compiler + tools: 800MB"), 1: ("A", "throw it away"), 2: ("A", "")}),
      N("f", "Final image", R, 800, st={1: ("G", "binary only: 20MB", ("bar", 0.1, "G")), 2: ("G", "20MB", ("bar", 0.1, "G"))}),
      N("c", "Cluster", R, 940, st={2: ("G", "pulls fast", "tick")})],
     [E("s", "b", {0: "B", 1: "B", 2: "B"}), E("b", "f", {1: "G", 2: "G"}), E("f", "c", {2: "G"})],
     cmd=["FROM golang AS build", "COPY --from=build /app /app", "smaller = faster, safer"])

card("Do not run containers as root",
     [N("a", "Attacker", L, 800, st={0: ("R", ""), 1: ("R", ""), 2: ("R", "")}),
      N("c", "Container", M, 800, st={0: ("R", "runs as root"), 1: ("R", "root blocked", "x"), 2: ("G", "UID 10001")}),
      N("h", "Host", R, 800, st={0: ("R", "exposed"), 1: ("G", "safe"), 2: ("G", "safe")}),
      N("p", "Cluster\npolicy", M, 940, st={1: ("G", "blocks root")})],
     [E("a", "c", {0: "R", 1: "R", 2: "R"}), E("c", "h", {0: "R", 1: "x", 2: "x"}), E("p", "c", {1: "G"})],
     cmd=["root in a container is risky", "many clusters block it", "USER 10001"])

card("Add a .dockerignore today",
     [N("x", "Build context", L, 800, w=240, st={0: ("R", ".git + node_modules", ("bar", 0.95, "R")), 1: ("R", ".env inside!", ("bar", 0.95, "R")),
                                                 2: ("G", "small", ("bar", 0.15, "G"))}),
      N("b", "docker build", M, 800, st={0: ("A", "slow"), 1: ("A", ""), 2: ("G", "fast")}),
      N("i", "Image", R, 800, st={0: ("A", "big"), 1: ("R", "secret leaked"), 2: ("G", "cache valid", "tick")})],
     [E("x", "b", {0: "R", 1: "R", 2: "G"}), E("b", "i", {0: "A", 1: "R", 2: "G"})],
     cmd=[".git  node_modules  *.log", ".env", "list them in .dockerignore"])

card("Free disk space on a build server",
     [N("i", "Unused\nimages", L, 660, st={0: ("B", ""), 1: ("G", "removed", "tick"), 2: ("G", "")}),
      N("v", "Volumes", R, 660, st={0: ("B", ""), 1: ("B", "kept"), 2: ("A", "check first!")}),
      N("d", "Disk", M, 960, w=300, h=120, st={0: ("R", "FULL", ("bar", 1.0, "R")), 1: ("A", "half full", ("bar", 0.5, "A")), 2: ("G", "clean", ("bar", 0.25, "G"))})],
     [E("i", "d", {0: "R", 1: "."}), E("v", "d", {0: "R", 1: ".", 2: "x"})],
     cmd=["docker system df", "docker system prune -af", "--volumes: check first"])

card("Always save the plan you apply",
     [N("c", "Code", L, 800, st={0: ("B", ""), 1: ("B", ""), 2: ("A", "changed later")}),
      N("p", "tfplan\nfile", M, 800, st={0: ("G", "reviewed"), 1: ("G", "reviewed"), 2: ("G", "saved artifact")}),
      N("a", "apply", R, 800, st={1: ("G", "exactly this", "tick"), 2: ("G", "ignores new code")})],
     [E("c", "p", {0: "G"}), E("p", "a", {1: "G", 2: "G"}), E("c", "a", {2: "x"})],
     cmd=["terraform plan -out=tfplan", "terraform apply tfplan", "store tfplan as an artifact"])

card("Remote state with locking",
     [N("a", "Person A", L, 660, st={0: ("B", "local state"), 1: ("G", "applies"), 2: ("G", "")}),
      N("b", "Person B", L, 940, st={0: ("B", "local state"), 1: ("A", "waits"), 2: ("A", "")}),
      N("k", "Lock", M, 800, st={1: ("R", "held by A"), 2: ("G", "")}),
      N("s", "Shared state", R, 800, st={0: ("R", "two copies differ", "x"), 1: ("G", "one copy", "tick"), 2: ("G", "S3, GCS, Azure Blob")})],
     [E("a", "s", {0: "x"}), E("b", "s", {0: "x"}), E("a", "k", {1: "G", 2: "G"}), E("b", "k", {1: "x", 2: "A"}), E("k", "s", {1: "G", 2: "G"})],
     cmd=["local state breaks with two people", "a lock allows one apply at a time", "S3, GCS and Azure Blob can lock"])

card("Connection refused vs connection timed out",
     [N("c", "Client", L, 800, st={0: ("B", ""), 1: ("A", "waits and waits", "spin"), 2: ("B", "")}),
      N("f", "Firewall", M, 800, st={0: ("G", "lets it in"), 1: ("R", "drops it"), 2: ("A", "check 2")}),
      N("h", "Host", R, 800, st={0: ("A", "nothing listens"), 1: ("A", ""), 2: ("A", "check 1: service")})],
     [E("c", "f", {0: "B", 1: "B", 2: "B"}), E("f", "h", {0: "G", 1: "x", 2: "G"}), E("h", "c", {0: "R"}, off=-26)],
     cmd=["refused: host answered, no", "timed out: no answer at all", "service first, then firewall"])


def _spread_rows() -> None:
    """A main row at y=800 plus a second row at y=940 leaves no room for the badges; lift the main row to 680 in those scenes."""
    for spec in SPECS.values():
        ys = {n["y"] for n in spec["nodes"]}
        if 800 in ys and 940 in ys and 660 not in ys:
            for n in spec["nodes"]:
                if n["y"] == 800:
                    n["y"] = 680


_spread_rows()
