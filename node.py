import raftos
import sys
import asyncio

# Define all 5 nodes in the cluster
nodes = [
    '172.28.0.2:8001',
    '172.28.0.3:8002',
    '172.28.0.4:8003',
    '172.28.0.5:8004',
    '172.28.0.6:8005'
]

async def run_node(node_id):
    me = nodes[node_id - 1]
    others = [n for n in nodes if n != me]
    
    await raftos.register(me, cluster=others)
    print(f"Starting Node {node_id} at {me}")

    while True:
        await asyncio.sleep(1)
        if raftos.get_leader() == me:
            print(f"[LEADER Node {node_id}] I am the leader")
        elif raftos.get_leader():
            print(f"[FOLLOWER Node {node_id}] Current leader: {raftos.get_leader()}")
        else:
            print(f"[Node {node_id}] No leader elected yet")

if __name__ == '__main__':
    idx = int(sys.argv[1])
    asyncio.run(run_node(idx))
