# Independent arithmetic audit of A simpler numerical range

**NO_GAP_FOUND** in the reduction from the moving covariance estimate (9), the coefficient certificate, or the all-order intersection. Version 1.0, 13 December 2026. This verdict takes the estimates up to (9), the return to the PDE, and the pairing theorem as inputs. Their analytic proofs are outside this arithmetic audit.

## Source and scope

I computed the Git blob identifiers of the local files under `research` and verified the packet's specified versions. All paths in the first six rows are relative to `2026-12-13-endpoint`.

| Source | Git blob |
| --- | --- |
| `audit_packet.md` | `05add5255139830c6de75e22f7c430047bd0371c` |
| `proof/clean.tex` | `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19` |
| `proof/gramian.md` [M] | `e91fca66b978161241e1228f316e9fe748ff0010` |
| `proof/endpoint.tex` | `7653f4d78b71301fa61f129ef9e7995975aae11b` |
| `code/verify_clean.py` | `ae5a11707b1343b066a413da3bead0870f6b01ce` |
| `code/verify_clean.txt` | `ec203fba2aabf7d9f485a8bf7dc1bd00a9870015` |
| `2026-12-13-explicit/proof/pairing.tex` [P] | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| `2026-12-13-explicit/proof/covariance.tex` | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| `2026-12-13-explicit/proof/directional.tex` | `7cd2df06801c74e9c5bf5323f1379fde931e310d` |
| `2026-12-13-characterization/proof/overlap.tex` | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| `2026-12-13-thresholds/proof/thresholds.tex` | `50b7746bb5cd83f07008a261c2822928fb35a93c` |

The SHA-256 of `clean.tex` is `169591977d94a6eccce0dde2b0481243e1cfa1d4757502a5713c6c43fea059a7`. I retrieved `launch_message.txt` from `lukasniebel/nonlocal_kinetic_KrylovSafonov` by Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50` and verified its object hash. The packet and launch contain identical 1,508-byte target blocks including both delimiters, SHA-256 `6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64`.

The change $k(t,x,v,w)=|w|^{d+2s}K(t,x,v,v+w)$ preserves measurability, senderwise evenness, the pointwise bounds for $w\ne0$ and the centered principal value. The endpoint theorem with its order restriction removed, and [P] through its covariance theorem, retain the target's domains, bounded classical solution, $L^\infty$ forcing, interior Euclidean norm, and dependence on the fixed tuple. The classical interpretation is the one stated in the overlap paper, §1. There is no new kernel regularity assumption. This is a sufficient region for the original estimate. It gives neither a necessity statement nor uniform constants as the tuple varies.

## Extraction from (9)

Set $r=(1-s)/s$, $\sigma=2/(1+r)$, $\Delta=2r/(1+r)$, and $z=d^{-1/2}$. Write $P=3/2+2r/3$ for the pairing branch and $S=3/4+(1+r)/(3dr)$ for the new one. Then

$$
12dr(P-S)=8dr^2+(9d-4)r-4.
$$

When the pairing theorem does not suffice but the proposed bound holds, $P<R\le S$. Therefore $8r^2+5r-4<0$ by $d\ge1$. This polynomial is increasing for $r\ge0$ and equals $1/2$ at $1/2$. Hence $0<r<1/2$, $\sigma>4/3$, and the restrictions $0<\rho\le6/5$ and $\sigma>9/10$ used through [M] (9) hold. The free parameter $l=1/2+r>0$ is admissible in [M] (4). Neither [M]'s rounded condition (A) nor its fixed choice $l=1/2$ is needed.

With $g=57/25$, introduce $m=\mu/(1-\delta)=(1+3r)/(10(1+3r/4))$ and $b=b_0^2/(1-\delta)=2g/(5(1+r/2))$. In [M] (9) the ratio $q(q-1)/\beta=q^2\sigma$ tends to $\sigma$, $\sigma\rho=\Delta$, $\zeta_q\to1$, and $\beta C_R\to0$ at fixed $\delta$. Extracting the coefficients of $R-1$ and $\Delta/\delta$ after multiplying the limit of $D_q/(d\Delta)$ by $1-\delta$ gives

$$
 A=\frac{0.158(1+l)}{4m}
 +\frac{\sigma(1+1/l)g^3\,0.0112}{b(6-\sigma)}
 +\frac{0.558}{b},
 \qquad B=\frac{\sigma(1+1/l)g^3\,0.0109}{b(4-\sigma)^2}.
$$

Here $\sigma/(6-\sigma)=1/(2+3r)$ and $\sigma/(4-\sigma)^2=(1+r)/(2(1+2r)^2)$. Exact rational simplification reproduces all four factors in `clean.tex`, including $0.0727776$ and $0.0708282$. Both $A$ and $B$ are positive. The accompanying script also checks the scalar exponential comparisons and the two series majorants feeding [M] (8).

Let $x=A(R-1)\ge0$, $v=\sqrt{B\Delta}>0$, and $w=\sqrt{x+v^2}+v$. The identity

$$
\frac{x+v^2/\delta}{1-\delta}-w^2
=\frac{(\delta w-v)^2}{\delta(1-\delta)}
$$

gives the minimum at $\delta=v/w\in(0,1/2]$. For $T=z/\sqrt{\Delta}$ the desired strict absorption is $w<T$. This is equivalent to $x<T^2-2Tv$ since the latter forces $T>2v$. This also covers $x=0$. Evaluating at $R=S$ is the worst case for fixed $d,s$. After multiplying the margin by $12ra$, where $a=(1+2r)^2(1+3r)(2+3r)>0$, its exact form is $Xz^2-2z\sqrt Y+W$ with the paper's $X,W,Y$. Strict positivity permits a tuple-dependent $\delta$ followed by $q>1$ near one before the rule varies. In the return to position observations, $q-1-\sigma\beta=(q-1)^2/q>0$.

## Direct polynomial proof

The independent script starts from the two extracted fractions above. Rational polynomial long division gives degrees $4,5,6,6,10$ for $a,aA,X,W,Y$ respectively, each division having zero remainder. For any row polynomial $\sum_j p_jr^j$ it uses direct polynomial multiplication to form $\sum_j p_j(u+vt)^j(1+t)^{12-j}$. This computes every coefficient with rational arithmetic and requires no sampled values or interpolation.

| Polynomial | Interval | Degrees tested | Minimum | Attained at |
| --- | --- | --- | --- | --- |
| $XW-Y$ | $[0,2/5]$ | $1,\ldots,12$ | $186154960923477/88134765625000>2$ | $1$ |
| $W-X$ | $[2/5,1/2]$ | $0,\ldots,12$ | $41460093729/4638671875>8$ | $0$ |
| $(X+W)^2-4Y$ | $[2/5,1/2]$ | $0,\ldots,12$ | $2295083420759797197849/21517276763916015625>106$ | $0$ |

The omitted constant on the first row is exactly zero. The leading coefficients equal the right endpoint values, and the substitution covers the remaining interval with $t\ge0$. For $0<r\le2/5$, $W>0$ and $XW>Y\ge0$ imply $X>0$ and strict positivity by completing the square. For $2/5\le r\le1/2$,

$$
 (X+W)(2/5)=286857292293/4638671875>0.
$$

Continuity and the third row give $X+W>2\sqrt Y$. Further $W-Xz>0$ follows from $W>X$ if $X\ge0$, and from $W>0$ otherwise. The identity $Xz^2+W=z(X+W)+(1-z)(W-Xz)$ gives the strict sign even at $z=1$. Thus inclusion of equality in the ratio condition is justified.

I ran the independent computation before inspecting the original verifier. In a separate comparison I passed the formal polynomial variable to the original `rows` function and checked all three rational function identities. I compared all 39 transformed coefficients with the original verifier's output from `coefficients`. Every rational value matched. The original verifier's standard output matched `code/verify_clean.txt` byte for byte.

## All orders

On $0<r<\infty$, $P$ strictly increases and $S$ strictly decreases. The preceding quadratic has exactly one positive root, so the minimum of their maximum occurs at

$$
r_*=\frac{8}{9d-4+\sqrt{(9d-4)^2+128d}}.
$$

It gives $R_*=3/2+16/[3(9d-4+\sqrt{(9d-4)^2+128d})]$. The script verifies this symbolically by parameterizing the crossing by $d=4(1+r)/(8r^2+9r)$, where the positive square root equals $16dr+9d-4$ for $d\ge1$. Evaluation at $r_0=4/(9d)$ gives $8dr_0^2+(9d-4)r_0-4=-16/(81d)<0$, hence $r_0<r_*$ and $3/2+8/(27d)<R_*$. Both stated weak ratio inequalities hold at every order.

## Reproduction

Run `python3 -B work/clean_independent.py --full` from the workspace root with assertions enabled. Tested on Python 3.9.6 with only the standard library. The script runs independently of the original verifier. Its SHA-256 is `a70dfe8b4a14daca07b566414a80214ac94279fbfec57e7d4bd04b428e72fb17`.
