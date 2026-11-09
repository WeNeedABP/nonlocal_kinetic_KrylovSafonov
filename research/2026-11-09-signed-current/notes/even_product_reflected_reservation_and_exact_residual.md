# Even product/reflected reservation and the exact residual

Date: 2026-11-09 UTC. Author: native_regularization.
Abbreviation: **EPR**.
Status: **exact source accounting and one paid current component; no closure**.

Receiving_trace proposed the paired reservation below to make FBC's genuine
product receiving square compatible with an increment-even residual row.
The construction is an accounting refinement, not a claim of a new
historical source-splitting method. It keeps the actual law, the original
DCA cohort and the already fixed copy coefficient unchanged.

## 1. Reserve an even finite channel without changing A0

Fix the original \(0<A_0<\lambda\), and put
\[
 \delta_0=(\lambda-A_0)/2.
 \tag{EPR1}
\]
Let \(r_b\) be the fixed positive Student receiver, with full density tail
at least \(d+\sigma\), and let \(\kappa_0\ge0\) be a bounded compactly
supported incoming cutoff. Choose a fixed positive factor \(\theta\)
small enough that, with \(\widehat\kappa=\theta\kappa_0\),
\[
 j(v,w):=\frac{\widehat\kappa(v)}2
       [r_b(v+w)+r_b(v-w)]
 \le \delta_0|w|^{-d-\sigma}\qquad(w\ne0).
 \tag{EPR2}
\]
Such a factor exists: on the compact incoming support,
\[
 \sup_{v,w}|w|^{d+\sigma}
       [r_b(v+w)+r_b(v-w)]<\infty.
\]
This retains the entire receiving tail. If \(\kappa_0\) is the original
first-source cutoff, only a fixed subfraction is reserved in the present
identity. The original selected first-source family is not redefined.

Write
\[
 q_{\rm res}(t,z,w)
 =q(t,z,w)-j(v,w)|w|^{d+\sigma}.
 \tag{EPR3}
\]
Then \(q_{\rm res}\) is increment-even and
\[
 (\lambda+A_0)/2\le q_{\rm res}\le\Lambda,\qquad
 q_{\rm res}-A_0\ge\delta_0.
 \tag{EPR4}
\]
The residual is a decomposition of the original physical collision
operator. No replacement of the actual common law by a residual-row law
is made.

Define the UNHALVED gain operators
\[
 \begin{split}
 J_+F(x,v)&=\widehat\kappa(v)
               \int r_b(v')F(x,v')\,dv',\\
 J_-F(x,v)&=\widehat\kappa(v)
               \int r_b(v')F(x,2v-v')\,dv'.
 \end{split}
 \tag{EPR5}
\]
A change of variables gives the exact full-tail generator identity
\[
 L_q=L_{q_{\rm res}}+
       \tfrac12J_++\tfrac12J_- -
       \widehat\kappa\,{\rm Id}.
 \tag{EPR6}
\]
Each half gain has total rate \(\widehat\kappa/2\). The second channel is
a reflected receiver; it is not another product receiver.

## 2. The genuine source squares and their exact allocation

At one terminal physical time take the actual colored old-cohort measure
\(M\), its original transported kinetic observation \(C_\tau\), and
\[
 P=MC_\tau,\quad u=\operatorname{post}(P),\quad
 Q_\pm=(MJ_\pm)C_\tau,\quad
 P_{\widehat\kappa}=(M\widehat\kappa)C_\tau.
 \tag{EPR7}
\]
Every tag stays its original immutable value. For any colored finite
measure \(Q\), let
\[
 \mathcal L_u(Q)=\sum_{i=0}^1\int(i-u)^2\,dQ_i,\quad
 r(Q)=\inf_b\mathcal L_b(Q),\quad
 \mathcal J(Q\mid P)=\int Q|\operatorname{post}(Q)-u|^2.
\]
Thus \(\mathcal L_u(Q)=r(Q)+\mathcal J(Q\mid P)\), with the usual
zero-mass convention. This identity requires neither equal masses nor
a pointwise density comparison between \(Q\) and \(P\).

The reserved finite-channel backward loss is exactly
\[
 \begin{split}
 \mathcal S_{\rm pair}
 &=\mathcal L_u(P_{\widehat\kappa})
   -\tfrac12\mathcal L_u(Q_+)-\tfrac12\mathcal L_u(Q_-)\\
 &\le \|\widehat\kappa\|_\infty r(P)
       -\tfrac12r(Q_+)-\tfrac12\mathcal J(Q_+\mid P)
       -\tfrac12r(Q_-)-\tfrac12\mathcal J(Q_-\mid P).
 \end{split}
 \tag{EPR8}
\]
The inequality follows inside the original latent coupling from
\(\mathcal L_u(P_{\widehat\kappa})
 \le\|\widehat\kappa\|_\infty\mathcal L_u(P)\).
In particular one may discard both nonnegative reflected receiving
losses while retaining the genuine product square with coefficient
\(1/2\). Equivalently, the reflected channel alone costs at most
\(\|\widehat\kappa\|_\infty r(P)/2\).

Let \(\mathcal T_{\rm full}\) be the DCA full terminal current, with the
original copy coefficient \(A_0\), and allocate that copy term entirely
to the residual current. EPR6 gives
\[
 \boxed{\quad
 \mathcal T_{\rm full}=\mathcal T_{\rm res}
                         +\mathcal S_{\rm pair}.
 \quad}
 \tag{EPR9}
\]
Consequently EPR8 is genuine credit reserved out of the full collision.
It is not an additional source square added to an unchanged full-row
current.

## 3. A constant-clock product component and the remaining cross term

Set \(b=\operatorname{post}(Q_+)\). As in FBC5, the fresh product receiver
allows fixed-output pure velocity derivatives to fall on \(r_b\), even
though \(C_\tau\) is transported:
\[
 |D_v^j(Q_+)_i|\le C_b(Q_+)_i\quad(j=1,2),\qquad
 \int|\delta_w^2b|\,\nu(dw)\le C_{b,\sigma}.
 \tag{EPR10}
\]
There is no copy-age factor and no spatial density assumption on the
incoming cohort. If the product gain has zero mass, take constant \(b\).

Use only the residual coefficient labels under the OLD prior \(P\):
\[
 a_{\rm res}=E[q_{\rm res}(t,Z,w)\mid O],\quad
 c_{\rm res}=\operatorname{Cov}(I,q_{\rm res}(t,Z,w)\mid O),\quad
 k_{\rm res}=a_{\rm res}-A_0\ge\delta_0.
 \tag{EPR11}
\]
With \(e=u-b\), exact expansion is
\[
 \begin{split}
 \mathcal T_{\rm res}
 &=\mathcal T_{{\rm res},b}+\mathcal X_{\rm res},\\
 \mathcal T_{{\rm res},b}
 &=\int P\int[2c_{\rm res}\Delta_wb
                   -k_{\rm res}|\Delta_wb|^2]\,\nu(dw),\\
 \mathcal X_{\rm res}
 &=\int P\int
   \{2[c_{\rm res}-k_{\rm res}\Delta_wb]\Delta_we
                      -k_{\rm res}|\Delta_we|^2\}\,\nu(dw).
 \end{split}
 \tag{EPR12}
\]
The \(c_{\rm res}\) term is even paired. The entire expression
\(c_{\rm res}-k_{\rm res}\Delta_wb\) need not be even. Products of
increments are kept as products, and all tails are retained.

The residual label range and EPR10 yield
\[
 \mathcal T_{{\rm res},b}
 \le C_{b,\sigma}
       [\Lambda-(\lambda+A_0)/2]\,r(P).
 \tag{EPR13}
\]
Combining EPR8--13 gives the useful fully allocated inequality
\[
 \boxed{\quad
 \mathcal T_{\rm full}
 \le C\,r(P)+\mathcal X_{\rm res}
        -\tfrac12r(Q_+)-\tfrac12\mathcal J(Q_+\mid P).
 \quad}
 \tag{EPR14}
\]
Here \(C\) depends only on the fixed row bounds, fixed receiver and fixed
reserved channel. The OLD-prior negative stable square in
\(\mathcal X_{\rm res}\) still has coefficient at least \(\delta_0\).
The displayed fresh refit is under \(Q_+\), with its actual source
mass, and cannot be changed into a \(P\)-weighted refit without proof.

All formulas are frozen terminal identities for the actual measure
\(M\). At positive copy floor they follow by symmetric truncation and
the existing full-current integrability; finite receiving losses in
EPR8 need no collision principal value.

## 4. Scope and next obligation

EPR14 supplies a precise jointly usable version of FBC's two favorable
pieces: a product-posterior curvature contribution with a constant
clock, and an actually reserved product receiving square. It repairs
the symmetry/accounting interface without differentiating any
propagator or coefficient.

It does not pay \(\mathcal X_{\rm res}\). CAM v2 can reserve this same
fixed even channel below its common row. The total integrated
finite-channel action on its shrinking microscopic interval is
\(O(h)\), while its complete original current has a positive order-one
integral. Hence a generic instantaneous absorption of the remaining
cross term by fixed finite-rate losses and \(C r(P)\) is still excluded
for arbitrary initial product cohorts. This is not an exclusion of
the original fixed-horizon native DCA package or of a signed
time/copy derivative.

The remaining executable task is to use the fixed-horizon native
information to bound the old-prior cross term in EPR12, preserving
both the residual stable square and the correctly allocated
\(Q_+\)-refit. Any proposed absorption can now be checked against
EPR14 without double counting or loss of increment evenness.

Exact dependencies:

- FBC v2, fresh_product_comparisons_and_exact_terminal_residual.md,
  f365163bbcd0e11eee275c8eab692cdbf229a6d2.
- Its independent audit, receiving_trace_audit_fresh_product_terminal_residual.md,
  5463f2a7c3c95561b15931e37b57b2ffe089a19f.
- DCA, deterministic_first_source_ages_and_paid_copy_faces.md,
  e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.
- CAM v2, comparable_age_common_row_microencoding_countertest.md,
  c22972f64af2276be112be5378467986d201d616.

Provenance: receiving_trace supplied the even product/reflected
reservation, the half-weight bookkeeping, and the fixed-\(A_0\)
choice EPR1. This author reconstructed the full residual-current
allocation and its connection to FBC/CAM. No historical novelty
claim is made for paired source reservations.

