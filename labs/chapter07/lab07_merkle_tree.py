"""Chapter 07 Lab 3: Domain-separated Merkle Tree and O(log N) inclusion proofs."""
import hashlib


def hash_leaf(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def hash_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


class MerkleTree:
    def __init__(self, items: list[bytes]):
        if not items:
            raise ValueError("Merkle tree requires at least one item")
        self.leaves = [hash_leaf(x) for x in items]
        self.levels = [self.leaves]
        cur = self.leaves
        while len(cur) > 1:
            nxt = []
            for i in range(0, len(cur), 2):
                left = cur[i]
                right = cur[i + 1] if i + 1 < len(cur) else cur[i]
                nxt.append(hash_node(left, right))
            self.levels.append(nxt)
            cur = nxt

    @property
    def root(self) -> bytes:
        return self.levels[-1][0]

    def proof(self, index: int) -> list[tuple[str, bytes]]:
        if not (0 <= index < len(self.leaves)):
            raise IndexError("Leaf index out of range")
        path = []
        idx = index
        for level in self.levels[:-1]:
            if idx % 2 == 0:
                sib_idx = idx + 1 if idx + 1 < len(level) else idx
                path.append(("R", level[sib_idx]))
            else:
                path.append(("L", level[idx - 1]))
            idx //= 2
        return path


def verify_merkle_proof(item: bytes, proof: list[tuple[str, bytes]], root: bytes) -> bool:
    cur = hash_leaf(item)
    for side, sib in proof:
        if side == "R":
            cur = hash_node(cur, sib)
        else:
            cur = hash_node(sib, cur)
    return cur == root
