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


# ---------------------------------------------------------------- batch 2
card("Never commit terraform.tfstate",
     [N("s", "tfstate\nfile", M, 800, st={0: ("R", "has passwords"), 1: ("G", "moved off disk")}),
      N("g", "Git repo", R, 800, st={0: ("R", "public to the team")}),
      N("b", "Encrypted\nbucket", R, 800, st={1: ("G", "encrypted", "tick"), 2: ("G", "restricted")}),
      N("p", "Anyone", L, 800, st={2: ("R", "everyone")}), N("a", "Few admins", L, 940, st={2: ("G", "allowed")})],
     [E("s", "g", {0: "R"}), E("s", "b", {1: "G"}), E("p", "b", {2: "x"}), E("a", "b", {2: "G"})],
     cmd=["*.tfstate  in .gitignore", "remote backend, encrypted", "restrict who can read it"])

card("for_each vs count",
     [N("i0", ["[0] logs", "logs", "logs"], L, 800, st={0: ("B", ""), 1: ("G", "stable key"), 2: ("G", "")}),
      N("i1", ["[1] data", "data", "data"], M, 800, st={0: ("R", "removed", "x"), 1: ("R", "removed", "x"), 2: ("R", "")}),
      N("i2", ["[2] cache", "cache", "cache"], R, 800, st={0: ("A", "becomes [1]!"), 1: ("G", "untouched", "tick"), 2: ("G", "")}),
      N("f", "for_each", M, 940, st={2: ("G", "use for named things", "tick")})],
     [E("i2", "i1", {0: "A"}, off=-24), E("f", "i1", {2: "G"})],
     cmd=["count: index numbers", "for_each: stable keys", "prefer for_each"],
     note=[("one removed, the rest shift", "A"), ("only that one goes", "G"), None])

card("Rename a resource without destroying it",
     [N("a", "aws_instance\n.web", L, 800, st={0: ("R", "destroy?"), 1: ("G", "same server")}),
      N("m", "moved block", M, 800, st={1: ("B", "state only")}),
      N("b", "aws_instance\n.app", R, 800, st={0: ("A", "create new?"), 1: ("G", "renamed", "tick")}),
      N("v", "Terraform\n1.1 or later", M, 940, st={2: ("G", "supported", "tick")})],
     [E("a", "b", {0: "x"}), E("a", "m", {1: "G"}), E("m", "b", {1: "G"})],
     cmd=["a plain rename = destroy + create", "moved { from = ...  to = ... }", "needs Terraform 1.1+"])

card("Undo the last commit, keep your work",
     [N("c1", "C1", L, 680, st={0: ("G", ""), 1: ("G", ""), 2: ("G", "")}),
      N("c2", "C2", M, 680, st={0: ("G", ""), 1: ("G", ""), 2: ("G", "")}),
      N("c3", "C3", R, 680, st={0: ("R", "removed", "x"), 1: ("R", "removed", "x"), 2: ("A", "already pushed")}),
      N("s", "Staged\nchanges", R, 940, st={1: ("G", "still yours", "tick")}),
      N("r", "Shared\nremote", R, 940, st={2: ("R", "others have it")})],
     [E("c1", "c2", {0: "G", 1: "G", 2: "G"}), E("c3", "s", {1: "G"}), E("c3", "r", {2: "G"})],
     cmd=["git reset --soft HEAD~1", "the changes stay staged", "never on shared commits"])

card("Lost a commit? Reflog finds it",
     [N("h", ["HEAD\nmoves", "git reset", "HEAD\nmoves"], L, 800, st={0: ("B", ""), 1: ("B", ""), 2: ("B", "")}),
      N("o", "Bad\nrebase", L, 940, st={1: ("B", "")}),
      N("r", "reflog", M, 800, w=240, st={0: ("G", "records every move"), 1: ("G", "records every move"), 2: ("A", "expires ~90 days", ("bar", 0.9, "A"))}),
      N("k", "Lost commit", R, 800, st={0: ("A", "looks lost"), 1: ("G", "rescued", "tick")})],
     [E("h", "r", {0: "G", 1: "G", 2: "G"}), E("o", "r", {1: "G"}), E("r", "k", {0: "G", 1: "G"})],
     cmd=["git reflog", "git checkout -b rescue SHA", "entries expire after ~90 days"])

card("Find the bad commit with bisect",
     [N("a", ["good\nv1.4", "1000\ncommits", "good\nv1.4"], L, 800, st={0: ("G", ""), 1: ("B", ""), 2: ("G", "")}),
      N("b", ["test the\nmiddle", "500", "test the\nmiddle"], M, 800, st={0: ("A", "binary search"), 1: ("A", "halves each step"), 2: ("A", "")}),
      N("c", ["bad\nHEAD", "250", "bad\nHEAD"], R, 800, st={0: ("R", ""), 1: ("B", "10 tests for 1000"), 2: ("R", "")}),
      N("t", "test.sh", M, 940, st={2: ("G", "run it for you", "tick")})],
     [E("a", "b", {0: "B", 1: "B", 2: "B"}), E("c", "b", {0: "B", 1: "B", 2: "B"}), E("t", "b", {2: "G"})],
     cmd=["git bisect start / bad / good v1.4", "git bisect run ./test.sh", "1000 commits need 10 tests"])

card("Stash work, switch branch",
     [N("w", "Uncommitted\nwork", L, 800, st={0: ("A", ""), 1: ("A", ""), 2: ("A", "")}),
      N("d", ["Stash\ndrawer", "wip login", "2 stashes"], M, 800, st={0: ("G", "saved aside"), 1: ("G", "has a name", "tick"), 2: ("G", "git stash list")}),
      N("b", "hotfix\nbranch", R, 800, st={0: ("B", "now free"), 2: ("B", "")})],
     [E("w", "d", {0: "G", 1: "G", 2: "G"}), E("d", "b", {0: "B", 2: "B"})],
     cmd=["git stash push -m \"wip login\"", "-m gives it a name", "git stash list"])

card("Rebase vs merge",
     [N("a", "main", L, 800, st={0: ("B", "")}), N("b", "your\ncommits", M, 800, st={0: ("G", "on top")}),
      N("c", "straight\nhistory", R, 800, st={0: ("G", "clean line", "tick")}),
      N("ma", "main", L, 680, st={1: ("B", "")}), N("fe", "feature", L, 940, st={1: ("B", "")}),
      N("mg", "merge\ncommit", M, 800, st={1: ("G", "joins both")}), N("hs", "true\nhistory", R, 800, st={1: ("G", "kept as is", "tick")}),
      N("tm", "Teammates", L, 800, st={2: ("B", "use this branch")}), N("rb", "rebased\nbranch", M, 800, st={2: ("R", "history rewritten")}),
      N("bk", "conflicts\nfor all", R, 800, st={2: ("R", "broken", "x")})],
     [E("a", "b", {0: "B"}), E("b", "c", {0: "G"}), E("ma", "mg", {1: "G"}), E("fe", "mg", {1: "G"}), E("mg", "hs", {1: "G"}),
      E("tm", "rb", {2: "B"}), E("rb", "bk", {2: "R"})],
     cmd=["git rebase main", "git merge --no-ff feature", "never rebase a shared branch"])

card("Cache dependencies in your pipeline",
     [N("l", "package-lock\n.json", L, 800, st={0: ("B", "its hash is the key")}),
      N("k", ["Cache key", "Cache hit", "Cache hit"], M, 800, st={0: ("G", "npm-a1b2c3"), 1: ("G", "found!", "tick"), 2: ("G", "found!")}),
      N("j", "Pipeline\njob", R, 800, st={1: ("G", "starts fast"), 2: ("G", "2 min, not 6", ("bar", 0.3, "G"))}),
      N("d", "npm\ndownload", M, 940, st={1: ("R", "skipped", "x")})],
     [E("l", "k", {0: "G"}), E("k", "j", {1: "G", 2: "G"}), E("d", "j", {1: "x"})],
     cmd=["key: hash of the lock file", "a hit skips the download", "saves minutes on every run"])

card("Pin third-party actions to a commit SHA",
     [N("au", "Action\nauthor", L, 800, st={0: ("A", ""), 1: ("A", "")}),
      N("tg", "tag v1", M, 800, st={0: ("R", "moved to bad code")}),
      N("sh", "SHA 3f2c1ab", M, 800, st={1: ("G", "cannot move", "tick"), 2: ("G", "pinned")}),
      N("pp", "Your\npipeline", R, 800, st={0: ("R", "runs bad code"), 1: ("G", "same code"), 2: ("G", "same code")}),
      N("dp", "Dependabot", L, 800, st={2: ("B", "opens a PR")})],
     [E("au", "tg", {0: "R"}), E("tg", "pp", {0: "R"}), E("au", "sh", {1: "x"}), E("sh", "pp", {1: "G", 2: "G"}), E("dp", "sh", {2: "G"})],
     cmd=["a tag can be moved", "a SHA cannot", "let Dependabot update the pins"])

card("Use OIDC, not long-lived cloud keys",
     [N("p", "Pipeline", L, 800), N("t", "Short-lived\ntoken", M, 800, st={0: ("G", "minutes only"), 1: ("G", "nothing to store"), 2: ("G", "")}),
      N("c", ["Cloud", "Cloud", "AWS, Azure,\nGCP"], R, 800, st={0: ("G", "access granted"), 1: ("G", ""), 2: ("G", "all support it", "tick")}),
      N("k", "Stored\nlong-lived key", L, 940, st={1: ("R", "no longer needed", "x")})],
     [E("p", "t", {0: "G", 1: "G", 2: "G"}), E("t", "c", {0: "G", 1: "G", 2: "G"}), E("k", "c", {1: "x"})],
     cmd=["id-token: write", "no secret to store or rotate", "works on AWS, Azure and GCP"])

card("Blue-green vs canary",
     [N("u", "Users", L, 800), N("r", "Router", M, 800),
      N("bl", "Blue v1", R, 680, st={0: ("B", "idle, ready"), 1: ("G", "95% of users"), 2: ("G", "takes all again")}),
      N("gr", "Green v2", R, 940, st={0: ("G", "100% at once"), 1: ("A", "5% first"), 2: ("R", "bad release", "x")})],
     [E("u", "r", {0: "B", 1: "B", 2: "B"}), E("r", "bl", {0: ".", 1: "G", 2: "G"}), E("r", "gr", {0: "G", 1: "A", 2: "x"})],
     cmd=["blue-green: switch all traffic", "canary: 5%, then grow", "rollback is instant"],
     note=[("two full environments", "B"), ("small share goes first", "A"), ("canary limits the damage", "G")])

card("Fix: exec format error",
     [N("im", ["Image", "Image", "Image\namd64 + arm64"], L, 800, st={0: ("R", "built for arm64"), 1: ("A", "arm64"), 2: ("G", "both CPUs", "tick")}),
      N("cp", "Machine", R, 800, st={0: ("R", "amd64 CPU"), 1: ("A", "amd64"), 2: ("G", "amd64")}),
      N("cm", "Compare", M, 800, st={1: ("A", "they differ")}),
      N("bx", "buildx", M, 940, st={2: ("G", "both platforms")})],
     [E("im", "cp", {0: "x", 2: "G"}), E("im", "cm", {1: "A"}), E("cp", "cm", {1: "A"}), E("bx", "im", {2: "G"})],
     cmd=["docker image inspect IMG", "uname -m", "docker buildx build --platform ..."])

card("Fix: port is already allocated",
     [N("n", "New\ncontainer", L, 800), N("pt", "Host port\n8080", M, 800, st={0: ("R", "already used"), 1: ("R", "already used"), 2: ("R", "busy")}),
      N("o", "Old\ncontainer", R, 800, st={1: ("A", "forgotten!"), 2: ("A", "stop it")}),
      N("p2", "Host port\n8081", M, 940, st={2: ("G", "free", "tick")})],
     [E("n", "pt", {0: "x", 1: "x", 2: "x"}), E("o", "pt", {1: "R", 2: "R"}), E("n", "p2", {2: "G"})],
     cmd=["docker ps", "ss -ltnp | grep :8080", "map a different host port"])

card("Fix: cannot connect to the Docker daemon",
     [N("c", "docker\nCLI", L, 800), N("d", "Docker\ndaemon", R, 800, st={0: ("R", "not running"), 1: ("G", "running"), 2: ("G", "running")}),
      N("g", "docker\ngroup", M, 940, st={1: ("R", "you are not in it"), 2: ("G", "you joined", "tick")})],
     [E("c", "d", {0: "x", 1: "x", 2: "G"}), E("g", "c", {1: "x", 2: "G"})],
     cmd=["systemctl status docker", "sudo usermod -aG docker $USER", "log out and back in"])

card("Fix: failed to push some refs",
     [N("m", "Your\nbranch", L, 800, st={0: ("R", "behind"), 1: ("G", "on top", "tick"), 2: ("A", "")}),
      N("r", "Remote\nmain", R, 800, st={0: ("A", "has new commits"), 1: ("G", ""), 2: ("R", "teammate's work lost")}),
      N("t", "Teammate", M, 940, st={0: ("B", "pushed first")})],
     [E("t", "r", {0: "G"}), E("m", "r", {0: "x", 1: "G", 2: "R"}), E("r", "m", {1: "A"}, off=-24)],
     cmd=["git pull --rebase origin main", "git push origin main", "avoid force push when shared"])

card("Fix: you are in detached HEAD state",
     [N("h", "HEAD", L, 800), N("c", "a commit\nor tag", M, 800), N("b", "main\nbranch", R, 800, st={0: ("B", "HEAD is not here"), 1: ("B", ""), 2: ("B", "")}),
      N("w", "new commit", L, 940, st={1: ("R", "can be lost", "x"), 2: ("G", "safe now", "tick")}),
      N("n", "my-fix\nbranch", R, 940, st={2: ("G", "git switch -c")})],
     [E("h", "c", {0: "G", 1: "G", 2: "G"}), E("h", "b", {0: "x", 1: "x"}), E("w", "c", {1: "R", 2: "G"}), E("c", "n", {2: "G"})],
     cmd=["you are on a commit, not a branch", "switching away loses new commits", "git switch -c my-fix"])

card("Fix: resource already exists",
     [N("s", "Terraform\nstate", L, 800, st={0: ("R", "does not know it"), 1: ("G", "now tracks it", "tick"), 2: ("G", "")}),
      N("c", "Cloud\nbucket", R, 800, st={0: ("B", "already there"), 1: ("B", ""), 2: ("B", "")}),
      N("p", "plan:\nno changes", M, 940, st={2: ("G", "confirmed", "tick")})],
     [E("s", "c", {0: "x"}), E("c", "s", {1: "G"}), E("s", "p", {2: "G"})],
     cmd=["terraform apply tries to create it", "terraform import ADDR ID", "terraform plan afterwards"])

card("Fix: CreateContainerConfigError",
     [N("p", "Pod", L, 800, st={0: ("R", "cannot start"), 1: ("R", "cannot start"), 2: ("G", "starts", "tick")}),
      N("c", "ConfigMap\nor Secret", R, 800, st={0: ("R", "missing"), 1: ("A", "wrong key name"), 2: ("G", "name + key + namespace")})],
     [E("p", "c", {0: "x", 1: "x", 2: "G"})],
     cmd=["kubectl describe pod POD", "kubectl get cm,secret -n NS", "check name, key, namespace"])

card("Fix: pod was Evicted",
     [N("p", "Pod", L, 800, st={0: ("R", "evicted", "x"), 1: ("R", "evicted", "x"), 2: ("G", "stays", "tick")}),
      N("n", "Node", 810, 800, w=260, h=140, st={0: ("R", "memory or disk low", ("bar", 1.0, "R")), 1: ("R", "memory or disk low", ("bar", 1.0, "R")),
                                                 2: ("G", "healthy", ("bar", 0.4, "G"))}),
      N("m", "Evicted: low\nephemeral storage", M, 940, st={1: ("A", "the message says which")})],
     [E("n", "p", {0: "R", 1: "R"}), E("n", "m", {1: "A"}), E("n", "p", {2: "G"})],
     cmd=["kubectl describe pod POD", "kubectl describe node NODE", "set requests, clean the disk"])

card("Fix: Address already in use",
     [N("a", "Your app", L, 800), N("pt", "Port\n8080", M, 800, st={0: ("R", "taken"), 1: ("R", "taken"), 2: ("R", "taken")}),
      N("o", "Other\nprocess", R, 800, st={0: ("A", "listening"), 1: ("A", "PID 4242"), 2: ("A", "stop it")}),
      N("p2", "Port\n8081", M, 940, st={2: ("G", "free", "tick")})],
     [E("a", "pt", {0: "x", 1: "x", 2: "x"}), E("o", "pt", {0: "R", 1: "R", 2: "R"}), E("a", "p2", {2: "G"})],
     cmd=["ss -ltnp | grep :8080", "ss shows the name and PID", "kill PID or use another port"])

card("Fix: no space left but df shows free space",
     [N("d", "Disk space", 165, 800, w=250, h=140, st={0: ("G", "70% free", ("bar", 0.3, "G")), 1: ("G", "70% free", ("bar", 0.3, "G")), 2: ("G", "70% free", ("bar", 0.3, "G"))}),
      N("i", "Inodes", 810, 800, w=250, h=140, st={0: ("R", "100% used", ("bar", 1.0, "R")), 1: ("R", "df -i shows it", ("bar", 1.0, "R")), 2: ("R", "100% used", ("bar", 1.0, "R"))}),
      N("t", "Millions of\ntiny files", M, 940, st={2: ("A", "sessions, mail")})],
     [E("t", "i", {2: "R"})],
     cmd=["df -h  looks fine", "df -i", "find / -xdev -type f | wc -l"])


# ---------------------------------------------------------------- batch 3: remaining cards
card("Scan your image in one command",
     [N("i", "Image", L, 800, st={0: ("B", "myapp:1.0"), 1: ("B", "myapp:1.0"), 2: ("B", "every build")}),
      N("t", "Trivy", M, 800, st={0: ("A", "scanning", "spin"), 1: ("R", "CVE found", "x"), 2: ("G", "clean", "tick")}),
      N("p", "Pipeline", R, 800, st={0: ("B", "waiting"), 1: ("R", "exit code 1"), 2: ("G", "continues")})],
     [E("i", "t", {0: "B", 1: "B", 2: "B"}), E("t", "p", {0: ".", 1: "x", 2: "G"})],
     cmd=["trivy image myapp:1.0", "--severity HIGH,CRITICAL --exit-code 1", "scan on build and on a schedule"])

card("Where secrets should live",
     [N("g", "Git repo", L, 660, st={0: ("R", "secret inside", "x"), 1: ("R", "secret inside", "x")}),
      N("v", "Vault", R, 800, st={1: ("G", "central store"), 2: ("G", "rotated + logged", "tick")}),
      N("a", "App", L, 940, st={1: ("B", "asks at runtime"), 2: ("B", "asks at runtime")})],
     [E("g", "v", {0: "x"}), E("a", "v", {1: "G", 2: "G"})],
     cmd=["not in Git, .env or images", "Key Vault, Secrets Manager, Secret Manager", "rotate and log every access"])

card("Find what is eating your disk",
     [N("d", "Disk", L, 800, st={0: ("R", "100% full", ("bar", 1.0, "R")), 1: ("A", "per mount", ("bar", 1.0, "A")), 2: ("A", "inodes too", ("bar", 1.0, "A"))}),
      N("b", "Biggest\npaths", R, 800, st={0: ("A", "du | sort -rh")}),
      N("m", "Mounts", R, 800, st={1: ("B", "df -h")}),
      N("i", "Inodes", R, 800, st={2: ("B", "df -i")})],
     [E("d", "b", {0: "A"}), E("d", "m", {1: "B"}), E("d", "i", {2: "B"})],
     cmd=["du -ah / | sort -rh | head -20", "df -h", "df -i"])

card("Who is using port 8080?",
     [N("a", "Your app", L, 800), N("pt", "Port\n8080", M, 800, st={0: ("R", "busy"), 1: ("R", "busy"), 2: ("R", "busy")}),
      N("o", "nginx", R, 800, st={0: ("A", "who?"), 1: ("A", "PID 1234"), 2: ("A", "sudo shows all")})],
     [E("a", "pt", {0: "x", 1: "x", 2: "x"}), E("o", "pt", {0: "R", 1: "R", 2: "R"})],
     cmd=["ss -tulpn | grep :8080", "-p shows the process name", "sudo ss -tulpn"])

card("Read service logs like a pro",
     [N("s", "nginx\nservice", L, 800, st={0: ("G", "running"), 1: ("G", "running"), 2: ("R", "errors")}),
      N("j", "journald", M, 800, st={0: ("B", "all logs"), 1: ("B", "all logs"), 2: ("B", "all logs")}),
      N("y", "You", R, 800, st={0: ("G", "follow live"), 1: ("A", "last hour"), 2: ("R", "errors only")})],
     [E("s", "j", {0: "G", 1: "G", 2: "R"}), E("j", "y", {0: "G", 1: "A", 2: "R"})],
     cmd=["journalctl -u nginx -f", "journalctl -u nginx --since '1 hour ago'", "journalctl -p err -b"])

card("Five commands for a slow server",
     [N("c", "CPU", L, 660, st={0: ("R", "top", ("bar", 0.9, "R")), 1: ("G", "ok", ("bar", 0.3, "G")), 2: ("G", "ok", ("bar", 0.3, "G"))}),
      N("m", "Memory", M, 660, st={0: ("G", "ok", ("bar", 0.4, "G")), 1: ("R", "free -h", ("bar", 0.95, "R")), 2: ("G", "ok", ("bar", 0.4, "G"))}),
      N("d", "Disk wait", R, 660, st={0: ("G", "ok", ("bar", 0.2, "G")), 1: ("G", "ok", ("bar", 0.2, "G")), 2: ("R", "iostat %util", ("bar", 1.0, "R"))}),
      N("s", "Slow\nserver", M, 940, st={0: ("A", "check CPU"), 1: ("A", "check memory"), 2: ("A", "check disk")})],
     [E("s", "c", {0: "R"}), E("s", "m", {1: "R"}), E("s", "d", {2: "R"})],
     cmd=["top", "free -h", "iostat -x 1"])

card("Managed identity beats secrets",
     [N("a", "Web app", L, 800, st={0: ("B", "no password"), 1: ("B", "no password"), 2: ("B", "no password")}),
      N("i", "Identity", M, 800, st={0: ("G", "auto rotated", "spin"), 1: ("G", "role granted"), 2: ("G", "token only")}),
      N("k", "Key Vault", R, 800, st={0: ("A", "locked"), 1: ("A", "locked"), 2: ("G", "opens", "tick")})],
     [E("a", "i", {0: "G", 1: "G", 2: "G"}), E("i", "k", {0: ".", 1: "A", 2: "G"})],
     cmd=["az webapp identity assign -g rg -n myapp", "give it a role on Key Vault", "no connection string in config"])

card("Three Azure CLI commands to know",
     [N("c", "az CLI", L, 800),
      N("s", "Subscription", R, 660, w=230, st={0: ("G", "which one?")}),
      N("g", "Resources", R, 800, st={1: ("B", "-o table")}),
      N("v", "VMs", R, 940, st={2: ("G", "state + IPs")})],
     [E("c", "s", {0: "G"}), E("c", "g", {1: "B"}), E("c", "v", {2: "G"})],
     cmd=["az account show", "az group list -o table", "az vm list -d"])

card("Private Endpoint vs Service Endpoint",
     [N("v", "Your VNet", L, 800),
      N("p", "Private IP\n10.0.0.5", M, 660, st={0: ("G", "stays inside"), 1: ("G", "stays inside"), 2: ("G", "strongest")}),
      N("pub", "Public IP", M, 940, st={1: ("A", "still exists"), 2: ("A", "still exists")}),
      N("s", "Storage", R, 800, st={0: ("G", "private"), 1: ("A", "backbone"), 2: ("G", "locked down")})],
     [E("v", "p", {0: "G", 2: "G"}), E("p", "s", {0: "G", 2: "G"}), E("v", "pub", {1: "A"}), E("pub", "s", {1: "A"})],
     cmd=["Private Endpoint: private IP in VNet", "Service Endpoint: public IP remains", "use Private for sensitive data"])

card("Protect resources with locks",
     [N("u", "Admin", L, 800),
      N("l", "Lock", M, 800, st={0: ("A", "CanNotDelete"), 1: ("A", "ReadOnly"), 2: ("A", "remove first")}),
      N("r", "Resource", R, 800, st={0: ("G", "delete blocked", "tick"), 1: ("G", "edit blocked", "tick"), 2: ("A", "unlocked")})],
     [E("u", "l", {0: "x", 1: "x", 2: "A"}), E("l", "r", {0: "A", 1: "A", 2: "."})],
     cmd=["az lock create --lock-type CanNotDelete", "ReadOnly blocks changes too", "even Owners remove the lock first"])

card("Stop public IPs with Azure Policy",
     [N("u", "Create\npublic IP", L, 800),
      N("p", "Azure Policy", M, 800, w=250, st={0: ("A", "Audit first"), 1: ("R", "Deny"), 2: ("R", "Deny")}),
      N("r", "Result", R, 800, st={0: ("A", "report only"), 1: ("R", "blocked", "x"), 2: ("G", "all subscriptions")}),
      N("mg", "Mgmt group", M, 940, st={2: ("B", "assign here")})],
     [E("u", "p", {0: "A", 1: "G", 2: "G"}), E("p", "r", {0: "A", 1: "x", 2: "G"}), E("mg", "p", {2: "B"})],
     cmd=["effect: Audit, see what breaks", "effect: Deny, block creation", "assign at the management group"])

card("IAM least privilege in practice",
     [N("r", "Role", L, 800, st={0: ("B", "no access"), 1: ("A", "too broad"), 2: ("G", "trimmed", "tick")}),
      N("a", "Last accessed", M, 800, w=250, st={1: ("B", "unused list")}),
      N("x", "Access\nAnalyzer", R, 800, st={2: ("G", "flags public")}),
      N("p", "Permissions", M, 940, st={0: ("G", "add one by one"), 1: ("R", "remove unused", "x")})],
     [E("p", "r", {0: "G"}), E("a", "r", {1: "R"}), E("x", "r", {2: "G"})],
     cmd=["start with no access", "generate-service-last-accessed-details", "IAM Access Analyzer"])

card("Block public S3 access account-wide",
     [N("w", "Internet", L, 800),
      N("b", "Account\nblock", M, 800, st={0: ("A", "4 settings on"), 1: ("G", "overrides"), 2: ("G", "active", "tick")}),
      N("s", "Bucket", R, 800, st={0: ("A", "policy mistake"), 1: ("G", "still private"), 2: ("G", "allow by exception")})],
     [E("w", "b", {0: "G", 1: "G", 2: "G"}), E("b", "s", {0: ".", 1: "x", 2: "x"})],
     cmd=["s3control put-public-access-block", "overrides bucket policy mistakes", "block at account, allow by exception"])

card("Spot instances can cut cost a lot",
     [N("s", "Spot\ninstance", L, 800, st={0: ("G", "up to 90% off"), 1: ("A", "2 min warning"), 2: ("G", "stateless job")}),
      N("w", "Spare\ncapacity", R, 660, st={0: ("B", "AWS has extra"), 1: ("R", "AWS wants it", "x")}),
      N("j", "Batch + CI", R, 940, st={2: ("G", "safe to repeat", "tick")})],
     [E("w", "s", {0: "G", 1: "R"}), E("s", "j", {2: "G"})],
     cmd=["spare capacity, large discount", "reclaimed with a 2 minute warning", "batch, CI runners, stateless workers"])

card("ALB vs NLB",
     [N("u", "Users", L, 800),
      N("a", "ALB", M, 660, st={0: ("B", "layer 7"), 1: ("B", "paths, hosts")}),
      N("n", "NLB", M, 940, st={1: ("G", "layer 4"), 2: ("G", "static IPs")}),
      N("t", "Targets", R, 800)],
     [E("u", "a", {0: "B", 1: "B"}), E("a", "t", {0: "B", 1: "B"}), E("u", "n", {1: "G", 2: "G"}), E("n", "t", {1: "G", 2: "G"})],
     cmd=["ALB: paths, hosts, headers", "NLB: TCP and UDP, very low latency", "NLB gives static IPs"])

card("Who am I? The first AWS check",
     [N("c", "You", L, 800),
      N("s", "sts", M, 800, st={0: ("B", "who am I?", "spin"), 1: ("G", "answers"), 2: ("G", "answers")}),
      N("a", "prod-account\nrole admin", R, 800, w=230, st={1: ("G", "ARN shown"), 2: ("R", "wrong profile!", "x")})],
     [E("c", "s", {0: "G", 1: "G", 2: "G"}), E("s", "a", {1: "G", 2: "A"})],
     cmd=["aws sts get-caller-identity", "account, user or role ARN", "catches the wrong profile at once"])

card("Set your project the safe way",
     [N("g", "gcloud", L, 800),
      N("p", "dev project", R, 660, st={0: ("G", "active"), 1: ("G", "configuration dev"), 2: ("G", "safe")}),
      N("q", "prod project", R, 940, st={1: ("A", "configuration prod"), 2: ("A", "separate")})],
     [E("g", "p", {0: "G", 1: "G", 2: "G"}), E("g", "q", {1: "A", 2: "A"})],
     cmd=["gcloud config list", "named configuration per environment", "gcloud config configurations create prod"])

card("Cloud Run or GKE?",
     [N("c", "Container", L, 800),
      N("r", "Cloud Run", R, 660, st={0: ("G", "scales to zero"), 1: ("G", "no cluster"), 2: ("G", "start here")}),
      N("k", "GKE", R, 940, st={0: ("A", "full control"), 1: ("A", "more to operate"), 2: ("A", "only if needed")})],
     [E("c", "r", {0: "G", 1: "G", 2: "G"}), E("c", "k", {0: "A", 1: "A", 2: "A"})],
     cmd=["Cloud Run: containers, no cluster", "GKE: control, more to operate", "start on Cloud Run"])

card("No service account keys: Workload Identity Federation",
     [N("e", "GitHub Actions\nAWS, Azure", L, 800, w=230, st={0: ("B", "own token"), 1: ("B", "own token"), 2: ("G", "no JSON key")}),
      N("w", "WIF", M, 800, st={0: ("A", "exchange", "spin"), 1: ("G", "short-lived"), 2: ("G", "expires")}),
      N("g", "Google\nCloud", R, 800, st={0: ("A", "waiting"), 1: ("G", "access", "tick"), 2: ("G", "no key to leak")})],
     [E("e", "w", {0: "B", 1: "B", 2: "B"}), E("w", "g", {0: ".", 1: "G", 2: "G"})],
     cmd=["trade your own token", "works with GitHub, AWS, Azure", "removes JSON key files"])

card("Set a budget alert before you build",
     [N("b", "Budget", L, 800, st={0: ("G", "50%", ("bar", 0.5, "G")), 1: ("A", "90%", ("bar", 0.9, "A")), 2: ("R", "100%", ("bar", 1.0, "R"))}),
      N("e", "Email alert", R, 660, st={0: ("G", "sent"), 1: ("A", "sent"), 2: ("R", "sent")}),
      N("q", "Quota", R, 940, st={2: ("G", "hard limit", "tick")})],
     [E("b", "e", {0: "G", 1: "A", 2: "R"}), E("q", "b", {2: "G"})],
     cmd=["alerts at 50, 90, 100 percent", "alerts do not stop spending", "pair with quotas for hard limits"])

card("What is a token?",
     [N("t", "Tokenizer", M, 660, st={0: ("B", "splits text"), 1: ("B", "about 4 chars"), 2: ("B", "counted")}),
      N("a", "deploy", L, 800, w=170, st={0: ("G", "1 token"), 1: ("G", "1 token"), 2: ("G", "1 token")}),
      N("b", "ment", M, 800, w=170, st={0: ("G", "1 token"), 1: ("G", "1 token"), 2: ("G", "1 token")}),
      N("c", "Price", R, 800, w=170, st={2: ("A", "per token")}),
      N("d", "Limit", M, 940, st={2: ("A", "per call")})],
     [E("t", "a", {0: "G", 1: "G", 2: "G"}), E("t", "b", {0: "G", 1: "G", 2: "G"}), E("b", "c", {2: "A"}), E("b", "d", {2: "A"})],
     cmd=["text becomes pieces", "English: about 4 characters", "price and limit count tokens"])

card("How tokenization works: BPE",
     [N("a", "d e p l o y", L, 800, w=230, st={0: ("B", "single letters")}),
      N("b", "de ploy", M, 800, st={1: ("A", "merge pairs", "spin")}),
      N("c", "deploy", R, 800, st={2: ("G", "1 token", "tick")}),
      N("z", "xylograph", R, 940, w=230, st={2: ("A", "splits in pieces")})],
     [E("a", "b", {1: "A"}), E("b", "c", {2: "G"}), E("c", "z", {2: "."})],
     cmd=["start with single characters", "merge the most frequent pairs", "common words become one token"])

card("The context window",
     [N("p", "Prompt", L, 800, st={0: ("B", "your text"), 1: ("A", "very long"), 2: ("G", "trimmed")}),
      N("w", "Window", M, 800, st={0: ("G", "fits", ("bar", 0.5, "G")), 1: ("R", "full", ("bar", 1.0, "R")), 2: ("G", "fits", ("bar", 0.6, "G"))}),
      N("a", "Answer", R, 800, st={0: ("G", "fits"), 1: ("R", "old text dropped", "x"), 2: ("G", "stays focused")})],
     [E("p", "w", {0: "G", 1: "R", 2: "G"}), E("w", "a", {0: "G", 1: "x", 2: "G"})],
     cmd=["prompt plus answer must fit", "past the limit, old text is dropped", "send only what the task needs"])

card("Temperature, simply",
     [N("m", "Model", L, 800),
      N("lo", "0.2", R, 660, st={0: ("B", "same answer"), 1: ("G", "code and facts")}),
      N("hi", "1.0", R, 940, st={1: ("A", "ideas"), 2: ("A", "varied")}),
      N("k", "Same\nknowledge", M, 940, st={2: ("G", "only sampling")})],
     [E("m", "lo", {0: "B", 1: "G"}), E("m", "hi", {1: "A", 2: "A"})],
     cmd=["low: predictable", "high: varied", "changes sampling, not knowledge"])

card("RAG vs fine-tuning",
     [N("q", "Question", L, 800),
      N("d", "Your docs", M, 660, st={0: ("G", "fetched live"), 2: ("G", "fresh facts")}),
      N("f", "Fine-tuned\nmodel", M, 940, st={1: ("A", "style, format"), 2: ("A", "tone")}),
      N("a", "Answer", R, 800)],
     [E("q", "d", {0: "G", 2: "G"}), E("d", "a", {0: "G", 2: "G"}), E("q", "f", {1: "A", 2: "A"}), E("f", "a", {1: "A", 2: "A"})],
     cmd=["RAG fetches documents at question time", "fine-tuning changes behaviour", "facts in RAG, style in fine-tuning"])

card("Embeddings and vector search",
     [N("t", "Text", L, 800, st={0: ("B", "to numbers", "spin"), 1: ("B", "[0.2, 0.9]"), 2: ("B", "your question")}),
      N("v", "Vectors", M, 800, st={0: ("G", "[0.2, 0.9]"), 1: ("G", "close = similar"), 2: ("G", "nearest chunks")}),
      N("r", "Match", R, 800, st={1: ("G", "same meaning"), 2: ("G", "not keywords", "tick")})],
     [E("t", "v", {0: "G", 1: "G", 2: "G"}), E("v", "r", {1: "G", 2: "G"})],
     cmd=["embedding = list of numbers", "similar meaning, nearby vectors", "finds closest chunks"])

card("Reduce hallucinations",
     [N("m", "Model", M, 800, st={0: ("R", "guessing", "x"), 1: ("G", "grounded"), 2: ("G", "honest")}),
      N("s", "Source text", L, 660, w=230, st={1: ("G", "answer from this")}),
      N("q", "Quote", R, 660, st={1: ("G", "line used", "tick")}),
      N("n", "I do not know", R, 940, w=230, st={2: ("G", "allowed", "tick")})],
     [E("s", "m", {1: "G"}), E("m", "q", {1: "G"}), E("m", "n", {2: "G"})],
     cmd=["give source, answer only from it", "ask it to quote the line", "allow I do not know"])

card("A prompt structure that works",
     [N("r", "Role", L, 660, st={0: ("B", "who it is")}),
      N("t", "Task", L, 800, st={0: ("B", "what to do"), 1: ("B", "what to do")}),
      N("f", "Format", L, 940, st={0: ("B", "shape"), 1: ("B", "shape")}),
      N("x", "Example", M, 800, st={1: ("G", "one good answer")}),
      N("i", "Long input", R, 800, st={2: ("G", "goes last", "tick")})],
     [E("r", "t", {0: "B"}), E("t", "f", {0: "B"}), E("f", "x", {1: "G"}), E("x", "i", {2: "G"})],
     cmd=["role, task, format", "add one example", "long input last"])

card("Why output tokens cost more",
     [N("i", "Input", L, 800, st={0: ("G", "cheap, parallel"), 1: ("G", "cheap"), 2: ("G", "cheap")}),
      N("m", "Model", M, 800, st={0: ("B", "reads at once"), 1: ("A", "one step per token", "spin"), 2: ("G", "short answer")}),
      N("o", "Output", R, 800, st={0: ("A", "costs more"), 1: ("R", "slow + costly"), 2: ("G", "cheap + fast")})],
     [E("i", "m", {0: "G", 1: "G", 2: "G"}), E("m", "o", {0: "A", 1: "R", 2: "G"})],
     cmd=["output is priced higher", "each token needs a model step", "ask for short answers, cap max tokens"])

card("How an AI agent loops",
     [N("m", "Model", M, 660, st={0: ("B", "picks a tool"), 1: ("A", "reads result"), 2: ("G", "next step")}),
      N("c", "Your code", R, 800, st={0: ("B", "runs it"), 1: ("B", "returns result"), 2: ("G", "runs next")}),
      N("t", "Tool", M, 940, st={0: ("G", "args"), 1: ("G", "result"), 2: ("G", "result")})],
     [E("m", "c", {0: "B", 2: "G"}), E("c", "t", {0: "G", 2: "G"}), E("t", "m", {1: "A"})],
     cmd=["model picks a tool and arguments", "your code runs it, returns result", "model decides the next step"])

card("What is Vertex AI?",
     [N("v", "Vertex AI", M, 800, w=250, st={0: ("B", "one platform"), 1: ("B", "one platform"), 2: ("B", "one platform")}),
      N("g", "Model Garden", L, 660, w=230, st={1: ("G", "Gemini + open")}),
      N("t", "Training", L, 940, st={0: ("G", "build")}),
      N("e", "Endpoints", R, 660, st={0: ("G", "serve"), 2: ("G", "pipelines")}),
      N("o", "Monitoring", R, 940, st={2: ("G", "watch")})],
     [E("t", "v", {0: "G"}), E("v", "e", {0: "G", 2: "G"}), E("g", "v", {1: "G"}), E("v", "o", {2: "G"})],
     cmd=["build and run ML and gen AI", "Model Garden: Gemini and open models", "training, endpoints, pipelines, monitoring"])

card("Call Gemini on Vertex AI",
     [N("c", "Your code", L, 800, st={0: ("B", "no API key"), 1: ("B", "no API key"), 2: ("B", "no API key")}),
      N("i", "IAM", M, 660, st={0: ("G", "your identity"), 1: ("G", "your identity")}),
      N("g", "Gemini", R, 800, st={0: ("G", "answers"), 1: ("G", "answers"), 2: ("G", "answers")}),
      N("r", "Region", M, 940, st={1: ("A", "near users"), 2: ("A", "check models")})],
     [E("c", "i", {0: "G", 1: "G"}), E("i", "g", {0: "G", 1: "G"}), E("c", "g", {2: "G"}), E("r", "g", {1: "A", 2: "A"})],
     cmd=["uses your project and IAM", "pick a region close to users", "check current model names in docs"])

card("Model drift in one minute",
     [N("t", "Training\ndata", L, 800, st={0: ("G", "matches")}),
      N("w", "Real data", L, 800, st={1: ("A", "slowly changes"), 2: ("A", "slowly changes")}),
      N("m", "Model", R, 800, st={0: ("G", "accurate", ("bar", 0.9, "G")), 1: ("A", "silently worse", ("bar", 0.6, "A")), 2: ("G", "retrained", ("bar", 0.9, "G"))})],
     [E("t", "m", {0: "G"}), E("w", "m", {1: "A", 2: "G"})],
     cmd=["real data differs from training", "accuracy drops, no error", "monitor, then retrain on a trigger"])

card("The three signals",
     [N("s", "Service", L, 800),
      N("m", "Metrics", R, 660, st={0: ("B", "when"), 1: ("B", "when"), 2: ("B", "when")}),
      N("l", "Logs", R, 800, st={1: ("A", "the details")}),
      N("t", "Traces", R, 940, st={2: ("G", "where")})],
     [E("s", "m", {0: "B", 1: "B", 2: "B"}), E("s", "l", {1: "A"}), E("s", "t", {2: "G"})],
     cmd=["metrics: what, in numbers", "logs: one event in detail", "traces: path across services"])

card("The four golden signals",
     [N("l", "Latency", L, 660, st={0: ("A", "slow?", ("bar", 0.7, "A")), 1: ("R", "pain", ("bar", 0.9, "R")), 2: ("R", "pain", ("bar", 0.9, "R"))}),
      N("t", "Traffic", R, 660, st={0: ("B", "requests", ("bar", 0.6, "B")), 1: ("B", "requests", ("bar", 0.6, "B"))}),
      N("e", "Errors", L, 940, st={0: ("G", "low", ("bar", 0.1, "G")), 1: ("R", "high", ("bar", 0.8, "R")), 2: ("R", "high", ("bar", 0.8, "R"))}),
      N("s", "Saturation", R, 940, w=230, st={0: ("G", "ok", ("bar", 0.3, "G")), 1: ("A", "filling", ("bar", 0.7, "A"))}),
      N("p", "Page", M, 800, st={2: ("R", "act now", "tick")})],
     [E("l", "p", {2: "R"}), E("e", "p", {2: "R"})],
     cmd=["latency, traffic, errors, saturation", "alert on what users feel", "page only for what needs action"])

card("What is a good deployment frequency?",
     [N("b", "One big\nrelease", L, 660, st={0: ("R", "risky", "x"), 1: ("R", "risky", "x")}),
      N("s", "Small\nchange", L, 940, st={0: ("G", "safe"), 1: ("G", "many a day"), 2: ("G", "many a day")}),
      N("d", "DORA", R, 800, st={0: ("B", "4 metrics"), 1: ("B", "4 metrics"), 2: ("G", "elite teams", "tick")})],
     [E("b", "d", {0: "x"}), E("s", "d", {1: "G", 2: "G"})],
     cmd=["frequency, lead time, failures, recovery", "elite teams deploy many times a day", "small changes are safer"])

card("Infrastructure as Code in one idea",
     [N("f", "Code files", L, 800, st={0: ("B", "describe it"), 1: ("B", "describe it"), 2: ("B", "same files")}),
      N("p", "Pull request", M, 660, w=250, st={1: ("G", "reviewed", "tick")}),
      N("e", "Environment", R, 800, w=230, st={0: ("G", "built"), 1: ("G", "built"), 2: ("G", "rebuilt")})],
     [E("f", "e", {0: "G", 2: "G"}), E("f", "p", {1: "G"}), E("p", "e", {1: "G"})],
     cmd=["servers and networks in files", "review them in pull requests", "rebuild on demand"])


card("Monorepo with many apps: build only what changed",
     [N("c", "Commit", L, 800, st={0: ("B", "one push"), 1: ("B", "touches api"), 2: ("B", "touches api")}),
      N("r", "Monorepo", M, 800, st={0: ("B", "apps/ + libs/"), 1: ("G", "path filter", "spin"), 2: ("G", "own CI")}),
      N("w", "web", R, 630, w=200, h=100, st={0: ("B", "idle"), 1: ("B", "unchanged"), 2: ("B", "untouched")}),
      N("a", "api", R, 800, w=200, h=100, st={0: ("B", "idle"), 1: ("A", "changed", "spin"), 2: ("G", "deployed", "tick")}),
      N("k", "worker", R, 970, w=200, h=100, st={0: ("B", "idle"), 1: ("B", "unchanged"), 2: ("B", "untouched")}),
      N("l", "shared lib", M, 970, w=230, st={2: ("A", "rebuilds users")})],
     [E("c", "r", {0: "B", 1: "G", 2: "G"}),
      E("r", "w", {0: "B"}), E("r", "a", {0: "B", 1: "A", 2: "G"}), E("r", "k", {0: "B"}),
      E("l", "a", {2: "A"})],
     cmd=["one repo, many apps", "paths: apps/api/**", "shared code triggers its users"])


def _spread_rows() -> None:
    """A main row at y=800 plus a second row at y=940 leaves no room for the badges; lift the main row to 680 in those scenes."""
    for spec in SPECS.values():
        ys = {n["y"] for n in spec["nodes"]}
        if 800 in ys and 940 in ys and 660 not in ys:
            for n in spec["nodes"]:
                if n["y"] == 800:
                    n["y"] = 680


_spread_rows()
