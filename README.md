<div align="center">

<img src="assets/hero.svg" alt="simomistralii: small, tested labs for hard problems" width="100%">

</div>

Open-source labs, each built around one hard question: what makes a problem hard, what a proof can guarantee, and what it takes to trust a key, a curve or a chain. Each one is tested, and each one says what it does not do.

- **Complexity and proof:** [np-lab](https://github.com/simomistralii/np-lab) is a workbench for attacking P vs NP, with hard instances whose answers are known, a claim checker that breaks a candidate algorithm and says where, exact circuit complexity, checked resolution proofs and the statement itself in Lean 4, and [pcc-lab](https://github.com/simomistralii/pcc-lab) writes proofs that a small checker re-checks without trusting the verifier.
- **Elliptic curves:** [ecdlp-lab](https://github.com/simomistralii/ecdlp-lab) measures why Q = k·P is easy one way and infeasible the other, and [curvecheck](https://github.com/simomistralii/curvecheck) audits six standard curves, from their seeds to a plain-words verdict.
- **Keys and chains:** [hd-wallet-lab](https://github.com/simomistralii/hd-wallet-lab) derives addresses on four chains from one phrase, [watchlab](https://github.com/simomistralii/watchlab) reads balances of public addresses and refuses keys, [chainlab](https://github.com/simomistralii/chainlab) reads chains through nodes you run yourself, [explorerlab](https://github.com/simomistralii/explorerlab) is a block explorer built on it that reads nothing else, [walletlab](https://github.com/simomistralii/walletlab) is a browser wallet that signs on your device and talks only to the nodes you configure, [rpc-mesh](https://github.com/simomistralii/rpc-mesh) turns several nodes you run into one dependable endpoint, with fallback, health checks and quorum, [registry-lab](https://github.com/simomistralii/registry-lab) is the one table of chain IDs, genesis hashes, endpoints, tokens and ABIs they can share, with a pinned source quoted for every fact, and [indexer-lab](https://github.com/simomistralii/indexer-lab) builds each address's history on EVM chains, Bitcoin, Litecoin, Dogecoin and Solana from your own nodes, checking every block (hashes, proof of work, signatures) before it stores it, and [orchestra-lab](https://github.com/simomistralii/orchestra-lab) starts Bitcoin Core, geth, a Solana validator, rpc-mesh and indexer-lab with one command, on Docker Compose or Kubernetes, then sends transactions on every chain and checks that the nodes, the mesh and the index all agree.
- **One language over them:** [UOL](https://github.com/simomistralii/uol) is a small language for programs that hold a key and talk to a chain, written in English, French or Arabic and parsed to one canonical AST. Programs declare a mode (read, sign or audit) that the compiler enforces, every address is decoded in full before it is signed or read, and signed writes are proven on Bitcoin regtest, anvil and a Solana validator. It signs with audited Rust code that runs inside UOL itself and keeps the recovery phrase and the private keys there, so its Python layer only ever sees a handle, wipes every block of memory it frees and lets no other process read the rest, signs a message only in its chain's own format (EIP-191, BIP-137, BIP-322 for Taproot addresses, Solana off-chain messages), never as a bare digest that could be a transaction's, refuses to sign an EIP-712 permit or marketplace order unless the program asks, checks SPV and EIP-1186 proofs on your own node, and Bitcoin headers from a checkpoint by the consensus rules, keeping the chain with the most work among your nodes, and supports PSBT and air-gapped EVM and Solana signing as QR text, animated QR codes included (ERC-4527, Keystone's Solana format and BCR-2020-005), Taproot, MuSig2 (also across machines in a PSBT, its secret nonce never leaving the Rust signer), FROST k-of-n signing (any 2 of 3 keyholders can spend, from a key no one ever held, each share kept by the Rust signer), Shamir backups and social recovery among guardians, key rotation with a proof signed by both keys, post-quantum signatures on packages, the audit log and the SBOM, contract calls and events decoded with a local ABI, with no explorer, streams of new blocks and events from several nodes at once, the tokens an address holds, found from the node's own logs rather than an explorer, and the approvals that let others move them, each with the transaction that revokes it (signing an unlimited approval or one to a plain address is refused unless the program says so), what a transaction will move, read from a trace on your node before it is signed, and a security checkup of an address in one call; it can ask a language model running on your own machine, never in a program that signs; it verifies Groth16 zero-knowledge proofs on BN254 locally and checks Ethereum's sync committee signatures as a consensus light client and proves balances, transactions and their receipts at the blocks the committee signed; it seals backups to a hybrid post-quantum key (ML-KEM-768 with secp256k1); its signer is tested for constant time with a dudect-style test. About 59 % of its specification is built, measured requirement by requirement, and its README says which part.
- **Attacking them:** [sec-lab](https://github.com/simomistralii/sec-lab) fuzzes every parser in the labs with a coverage-guided fuzzer, holds the labs that read the same formats to each other, and measures whether secret-handling code takes time, or a code path, that depends on the secret. What it found is fixed in the labs, each with a regression test.

All of them are MIT licensed, except UOL's compiler and tooling, which are Apache-2.0 as its specification asks. The Python labs run on Python 3.10 or newer; walletlab is TypeScript and runs in the browser; UOL is Rust with a Python sidecar.

**Read them all in one place: [simomistralii.github.io/docs-site](https://simomistralii.github.io/docs-site/).** Every lab's README and docs, copied from its repository at a pinned commit, with a map of how the labs fit together and a getting-started path.

<img src="assets/divider.svg" alt="" width="100%">

## The labs

<p align="center">
  <a href="https://github.com/simomistralii/np-lab"><img src="assets/card-np-lab.svg" width="49%" alt="np-lab: a workbench for attacking P vs NP"></a>
  <a href="https://github.com/simomistralii/pcc-lab"><img src="assets/card-pcc-lab.svg" width="49%" alt="pcc-lab: proof-carrying code in miniature"></a>
  <a href="https://github.com/simomistralii/ecdlp-lab"><img src="assets/card-ecdlp-lab.svg" width="49%" alt="ecdlp-lab: Q = k·P, easy one way, 2^128 the other"></a>
  <a href="https://github.com/simomistralii/curvecheck"><img src="assets/card-curvecheck.svg" width="49%" alt="curvecheck: curve forensics, with the working shown"></a>
  <a href="https://github.com/simomistralii/hd-wallet-lab"><img src="assets/card-hd-wallet-lab.svg" width="49%" alt="hd-wallet-lab: one BIP-39 phrase, two curves, six addresses"></a>
  <a href="https://github.com/simomistralii/watchlab"><img src="assets/card-watchlab.svg" width="49%" alt="watchlab: public addresses in, balances out"></a>
  <a href="https://github.com/simomistralii/chainlab"><img src="assets/card-chainlab.svg" width="49%" alt="chainlab: a multi-chain platform on nodes you run"></a>
  <a href="https://github.com/simomistralii/explorerlab"><img src="assets/card-explorerlab.svg" width="49%" alt="explorerlab: a block explorer that reads only your nodes"></a>
  <a href="https://github.com/simomistralii/walletlab"><img src="assets/card-walletlab.svg" width="49%" alt="walletlab: a wallet that talks only to your nodes"></a>
  <a href="https://github.com/simomistralii/rpc-mesh"><img src="assets/card-rpc-mesh.svg" width="49%" alt="rpc-mesh: many nodes you run, used as one"></a>
  <a href="https://github.com/simomistralii/registry-lab"><img src="assets/card-registry-lab.svg" width="49%" alt="registry-lab: one table of chains, with a source for every fact"></a>
  <a href="https://github.com/simomistralii/indexer-lab"><img src="assets/card-indexer-lab.svg" width="49%" alt="indexer-lab: full address history from nodes you run"></a>
  <a href="https://github.com/simomistralii/orchestra-lab"><img src="assets/card-orchestra-lab.svg" width="49%" alt="orchestra-lab: every node and every lab, with one command"></a>
  <a href="https://github.com/simomistralii/sec-lab"><img src="assets/card-sec-lab.svg" width="49%" alt="sec-lab: every lab, attacked from outside"></a>
  <a href="https://github.com/simomistralii/uol"><img src="assets/card-uol.svg" width="49%" alt="uol: one language for keys and chains, in three tongues"></a>
</p>

| Lab | What it is | Install |
| --- | --- | --- |
| [np-lab](https://github.com/simomistralii/np-lab) | A P vs NP research bench (hard instance families, a claim checker for candidate algorithms, exact circuit complexity, checked resolution proofs, the barriers as a checklist, P and NP in Lean 4) on top of solvers, reductions and benchmarks for ten NP-hard problems | `pip install np-hard-lab` |
| [pcc-lab](https://github.com/simomistralii/pcc-lab) | A tiny language whose verifier writes certificates a small checker re-checks | `pip install pcc-lab` |
| [ecdlp-lab](https://github.com/simomistralii/ecdlp-lab) | Elliptic curve scalar multiplication, and the measured cost of reversing it | `pip install ecdlp-lab` |
| [curvecheck](https://github.com/simomistralii/curvecheck) | Curve forensics for six curves: seeds re-derived, SafeCurves criteria, a verdict per curve | `python -m curvecheck report` (from a clone) |
| [hd-wallet-lab](https://github.com/simomistralii/hd-wallet-lab) | BIP-39, BIP-32 and SLIP-0010 derivation for four chains, checked against the published vectors | `pip install hd-wallet-lab` |
| [watchlab](https://github.com/simomistralii/watchlab) | Read-only balances for public addresses, with key material refused | `pip install watchlab` |
| [chainlab](https://github.com/simomistralii/chainlab) | Multi-chain reads, indexing and analysis through nodes you run yourself | `pip install chainlab` |
| [explorerlab](https://github.com/simomistralii/explorerlab) | A block explorer for eleven chains, built on chainlab, that reads only the nodes you configure | `explorerlab serve` (from a clone) |
| [walletlab](https://github.com/simomistralii/walletlab) | A non-custodial browser wallet for five chains: keys encrypted and used on your device, transactions sent only to the nodes you configure | `npm install && npm run dev` (from a clone) |
| [rpc-mesh](https://github.com/simomistralii/rpc-mesh) | Fallback, rotation, health checks and quorum over several nodes you run, as a library, a CLI and a local endpoint | `pip install git+https://github.com/simomistralii/rpc-mesh` |
| [registry-lab](https://github.com/simomistralii/registry-lab) | Chain IDs, genesis hashes, CAIP-2 ids, endpoints, tokens and ERC ABIs for 22 chains, each fact quoted from a pinned source and re-derived where possible | `pip install git+https://github.com/simomistralii/registry-lab` |
| [indexer-lab](https://github.com/simomistralii/indexer-lab) | A self-hosted indexer for EVM chains, Bitcoin, Litecoin, Dogecoin and Solana: transfers, UTXO spends and balance changes by address, every block checked before it is stored, reorgs rolled back, a local query API | `pip install git+https://github.com/simomistralii/indexer-lab` |
| [orchestra-lab](https://github.com/simomistralii/orchestra-lab) | Docker Compose and Kubernetes for Bitcoin Core (regtest), geth (dev), a Solana test validator, rpc-mesh and indexer-lab: pinned official images, nodes with no route out, and a demo that checks everything end to end | `./orchestra demo` (from a clone) |
| [sec-lab](https://github.com/simomistralii/sec-lab) | Coverage-guided fuzzing of the labs' parsers, differential tests between labs that read the same formats, and dudect timing and code-path checks on secret-handling code, with every finding fixed upstream | `pip install git+https://github.com/simomistralii/sec-lab` |
| [UOL](https://github.com/simomistralii/uol) | A language for wallets, nodes and chains: English, French and Arabic surfaces on one canonical AST, read/sign/audit modes enforced by the compiler, addresses validated before use, compiled to JavaScript, WebAssembly and C for the pure subset; test networks only | `cargo build --release` (from a clone) |

<img src="assets/divider.svg" alt="" width="100%">

<div align="center">

<img src="assets/map.svg" alt="How the fifteen labs relate: np-lab, curvecheck and pcc-lab on hardness, audit and proof; ecdlp-lab, hd-wallet-lab, watchlab and chainlab from one-way math to reading a chain on your own node; explorerlab, a block explorer built on chainlab; walletlab, a browser wallet that signs with the same derivation paths as hd-wallet-lab; rpc-mesh, chainlab's fallback and quorum layer as its own repo; registry-lab, one cited table of chain facts; indexer-lab, address history on five chain families read through rpc-mesh and checked before it is stored; orchestra-lab, the nodes, rpc-mesh and indexer-lab started with one command and checked end to end; sec-lab, fuzzing and timing checks run against the other labs; UOL, one language over the labs, written in English, French or Arabic" width="100%">

<img src="assets/footer.svg" alt="tested code, measured numbers, stated limits" width="100%">

</div>

<sub>The figures on this page are drawn by <a href="tools/render.py">tools/render.py</a> from <a href="tools/labs.json">tools/labs.json</a>, with no scripts and no external services. They hold still if your system asks for reduced motion.</sub>
