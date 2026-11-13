# Gaussian output scores give a negative top-degree square

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **GOT**, version 2.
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
 A_{N,i}=P_N(R_ND_i).
\]
Write the actual focal variable as F=X+tau V and define the centered
coefficient, globally whenever the displayed conditional L2 projection
is taken,
\[
 C^\circ_{N,i}
   =P_N[R_N(F_i-O_i)]
   =P_N[R_N(\tau D_i-\epsilon Z_i)] .
 \tag{GOT0}
\]
Fiberwise or after compact output localization this equals
\(P_N(R_NF_i)\), because \(P_N(R_NO_i)=0\).
Below C_N means this centered version. No unweighted second X moment
is presumed.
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

The exact local identity needs no unweighted X moment. Globally the
combined transport is already covered by SPC-G's fixed-degree
coefficient and localization bounds. The nonnegative right side in
GOT2 can always be read as an extended integral of the CENTERED
top-degree coefficient; it is not a hidden assertion that R_N F has
an unweighted square moment.

For SPC-G's receiver rho=c exp(-<y>), the centered coefficient is in
fact square integrable at each fixed degree and positive parameter
strip, without an X moment. Conditional on (O,X,V,I), the Gaussian Z
has density proportional to
\[
 \varphi(z)\rho((O-X-\epsilon z)/\tau).
\]
Its ratio to the Gaussian, before normalization by a constant depending
only on epsilon/tau, lies between exp(-C epsilon|z|/tau) and
exp(C epsilon|z|/tau). At fixed degree, finite-dimensional equivalence
of polynomial norms therefore gives
\[
 E[|Z|^2 P(Z)^2\mid O,X,V,I]
       \le C_{N,\epsilon/\tau}
          E[P(Z)^2\mid O,X,V,I]
\]
for every polynomial P of degree at most N. One can verify the
uniform constant by bounding the numerator and denominator by the two
fixed Gaussian exponential tilts and minimizing the denominator on the
unit coefficient sphere. Apply this to
P(Z)=I-p_N(O,V-(O-X-epsilon Z)/tau), then integrate.
Together with SPC-G's finite E[R_N^2|D|^2], GOT0 is square integrable.
The constant may depend on fixed N and the positive floor; no uniform
degree estimate is inferred.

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
 F=O+\tau D-\epsilon Z.
\]
Thus C_N=tau*A_N-epsilon*P_N(R_N Z), and substituting this identity
in GOT2 cancels the explicit negative A_N square.

This agrees exactly with the receiver-score identity of PGRS.
Conditional Gaussian integration by parts at fixed O gives
\[
 P_N(R_N Z_i)
 =-\frac\epsilon\tau\left[
       \partial_{d_i}p_N+P_N(R_N\partial_i\log\rho(Y))\right].
\]
Indeed differentiate R_N r(D) against the conditional Y density
rho(Y) phi_epsilon(O-X-tau Y); the term containing
R_N partial_D r vanishes by the normal equations. The remaining
derivative of p_N is a degree-at-most-(N-1) polynomial. Projecting
onto the top block gives
\[
 Q_N(R_N Z_i)
   =-\frac\epsilon\tau
            Q_N(R_N\partial_i\log\rho(Y)).             \tag{GOT6}
\]
Consequently the exact transport can also be written
\[
 \mathcal T_N
   =\frac2\tau\sum_i
      \langle A_{N,i},Q_N(R_N\partial_i\log\rho(Y))\rangle.
 \tag{GOT7}
\]
This is the PGRS top-degree score formula. The bounded-focal lemma
uses an EXTRA bounded multiplier assumption in GOT3; the displayed
negative square is not an additional free debit in the general
unbounded experiment.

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

Version record: v1 was 92a4a2b9bad46fd60d6dc3d79e8929e2236fc1c5.
Version 2 centers the focal coefficient by O, removes any possible
reading that an unweighted X second moment is universally available,
and records the exact Gaussian/receiver-score reconciliation. The
bounded-focal dyadic estimate and its conditional scope are unchanged.
