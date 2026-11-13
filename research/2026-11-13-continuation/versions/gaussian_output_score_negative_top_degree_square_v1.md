# Gaussian output scores give a negative top-degree square

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **GOT**, version 1.
Status: exact regression identity and a bounded-focal conditional estimate;
independent audit requested. The actual unbounded-focal extension is open.

This uses the FIXED spatial Gaussian already in PGRS/SPC-G. It gives
an alternative expression for transport with a useful negative square.
It does not add Gaussian noise to the observed velocity coordinate.

## 1. Same polynomial experiment and the Gaussian output score

Use the actual finite positive parent and observation of SPC-G:
\[
 O=X+\tau Y+\epsilon Z,\qquad D=V-Y,\quad
 Z\sim N(0,\mathrm{Id}),\quad \epsilon>0.
\]
The artificial Y can be SPC-G's fixed all-moment receiver. Let
P_N be conditional projection onto degree-at-most-N polynomials in D,
with coefficients measurable in O. Write
\[
 p_N=P_N I,\quad R_N=I-p_N,\quad
 Q_N=P_N-P_{N-1},\qquad P_{-1}=0.
\]
All inner products below are under this SAME complete observation law,
with its finite mass. A conditional version in each O fiber is equivalent.

Set
\[
 A_{N,i}=P_N(R_ND_i),\qquad
 C_{N,i}=P_N[R_N(X_i+\tau V_i)] .
\]
For every polynomial r of degree at most N-1,
\[
 \langle A_{N,i},r\rangle
      =\langle R_N,D_i r\rangle=0.
\]
Thus A_(N,i) lies in the TOP orthogonal degree block Q_N.

The output Gaussian score is
\[
 \partial_{o_i}\log\varphi_\epsilon(o-X-\tau Y)
       =(X_i+\tau Y_i-o_i)/\epsilon^2 .
\]
Differentiate the normal equations at fixed physical parent.
The basis polynomials in D have no O derivative, and the resulting
predictor derivative is again in P_N. Since P_N(R_N o_i)=0 and
Y=V-D, this gives the exact identity
\[
 \boxed{\quad
 \partial_{o_i}p_N
       =\epsilon^{-2}(C_{N,i}-\tau A_{N,i}).
 \quad}
 \tag{GOT1}
\]
No conditional inverse covariance estimate is inserted.

Consequently the ACTUAL polynomial transport is
\[
 \begin{split}
 {\cal T}_N
 &=2E[R_ND\cdot\nabla_O p_N]\\
 &=\frac2{\epsilon^2}\left(
       \langle A_N,C_N\rangle-\tau\|A_N\|_2^2\right)\\
 &\le\frac1{2\tau\epsilon^2}
           \sum_i\|Q_N[R_N(X_i+\tau V_i)]\|_2^2 .
 \end{split}
 \tag{GOT2}
\]
The last step completes the square and uses A_N in Q_N.
The negative \(-2\tau\|A_N\|^2/\epsilon^2\) must not be omitted
before this completion.

At each fixed finite N, SPC-G's moment and output-localization arguments
justify GOT1--2 globally on positive tau strips. If X moments are needed
for the displayed squared term, an available fixed moment above two,
together with the higher D moments and Hölder, suffices at that finite
degree. The exact local identity remains valid before such a global
moment passage.

## 2. A self-contained bounded-focal degree sum

Here is a conditional estimate with a precise EXTRA premise. Suppose
the actual focal variable \(F=X+\tau V\) obeys |F|<=B pointwise on
the entire parent measure under consideration. This is not assumed for
the full native process.

For one component F_i, multiplication M_(F_i) is then a bounded operator
on the complete observation Hilbert space. Let K>=1 and decompose it
orthogonally into
\[
 Q_0,\ldots,Q_{K-1},\quad Q_K=\mathrm{Id}-P_{K-1}.
\]
The last block includes every nonpolynomial residual, not just a final
finite polynomial block. The operator
\[
 {\cal U}_K
   =\sum_{0\le j<k\le K}Q_j M_{F_i}Q_k
\]
is the strict upper block-triangular part. It satisfies
\[
 \|{\cal U}_K\|_{\rm op}
       \le C\log(K+2)\|F_i\|_\infty .
 \tag{GOT3}
\]
A direct proof is enough here. Pad the block list with zero blocks to
a power of two. Split it recursively into two halves. At each depth,
retain the rectangular blocks from the later half of each interval to
its earlier half. Their domains are mutually orthogonal and their
ranges are mutually orthogonal, so the sum at that depth has norm at
most \(\|M_{F_i}\|_{\rm op}\). There are O(log(K+2)) depths, and each
strict-upper matrix entry occurs at exactly one depth. Summing proves
GOT3 without a matrix-analysis citation.

Since \(R_j=(\mathrm{Id}-P_j)I\),
\[
 {\cal U}_K I=\sum_{j<K}Q_j(F_iR_j).
\]
Its summands are orthogonal. Thus
\[
 \sum_{j<K}\|Q_j(F_iR_j)\|_2^2
    \le C\log^2(K+2)\|F_i\|_\infty^2\|I\|_2^2 .
 \tag{GOT4}
\]
For a binary bit, \(\|I\|_2^2\) is at most the finite parent mass.
Combining GOT2--4 gives
\[
 \boxed{\quad
 \frac1K\sum_{N<K}{\cal T}_N
    \le \frac{C B^2\log^2(K+2)}
                   {K\tau\epsilon^2}\,\mu(1).
 \quad}
 \tag{GOT5}
\]
Only the positive upper transport is bounded; no absolute-current
claim is made. No raw multiplication-by-D norm appears in GOT5.

On a fixed positive floor, integrating d tau/tau adds only its finite
logarithmic length. If this bounded-focal premise and SPC-G's uniform
physical ledger held on the SAME actual family, one could choose K
large at the fixed floor, preserve the common fine/source faces, and
make this averaged upper transport arbitrarily small.

## 3. The actual obstruction is still present

The full native focal variable X+tau V is unbounded. Endpoint polynomial
moments do not imply a bounded multiplication operator, so GOT3 cannot
be applied to it without an additional argument.

Truncating F to F_R gives GOT5 with B=R but leaves
\(Q_N[(F-F_R)R_N]\). The residual R_N is an unbounded polynomial
projection. Its tail cannot be paid merely by the tail probability of F,
nor by the boundedness of I. Degree-dependent coefficient estimates
may grow fast enough to destroy the desired K gain. No compatible
R-versus-K estimate is supplied here.

There is also an exact cancellation to preserve when exploring tails:
\[
 F=\tau D+(X+\tau Y).
\]
The unbounded linear-in-D part contributes tau*A_N to C_N and cancels
the explicit negative square in GOT2. Bounding C_N by its full size
can therefore discard important structure. Conversely treating
X+tau Y as bounded does not retain that negative square for free.

Adding an independent Gaussian to D is not a free regularization.
If D is replaced by V-Y+Z_v, physical transport is D-Z_v.
Gaussian integration by parts then produces
\(2\operatorname{Var}(Z_v)E[\nabla_Dp_N\cdot\nabla_Op_N]\).
It is an additional term, not the old polynomial transport.
Letting its variance depend on tau adds another explicit derivative.
None of these changed experiments is used in GOT1--5.

The result is therefore an exact new top-degree identity and a scoped
bounded-focal lemma. A source-aware or score-aware estimate for its
actual unbounded focal remainder remains to be proved.

Exact sources:
- PGRS 3c8c348a7e3b15516f1748669c431284c87ee92b and its audit
  082a9fb4e49e19aefd229ac1caafc0d0e1c008e4.
- SPC-G e489322fab3867442e0928e481de3d1d6f650e41 and its audit
  2a0fef3c532d21c6a61c37103b1269a33454da73.
- SPC 1e1b06e24fc87de902e1325ee228a517ba72051d.
- PBC 557d43ccc4135447364fda7a07febcf1c42fc637, for the distinct
  failed generic raw-velocity graph estimate.
