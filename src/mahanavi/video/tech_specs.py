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


def _spread_rows() -> None:
    """A main row at y=800 plus a second row at y=940 leaves no room for the badges; lift the main row to 680 in those scenes."""
    for spec in SPECS.values():
        ys = {n["y"] for n in spec["nodes"]}
        if 800 in ys and 940 in ys and 660 not in ys:
            for n in spec["nodes"]:
                if n["y"] == 800:
                    n["y"] = 680


_spread_rows()
