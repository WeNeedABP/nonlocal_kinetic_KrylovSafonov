# One actual receiver across every output and horizon

**JFR31 v1, 18 November 2026.** Author: `/root`.
Status: exact auxiliary algebra and native-current reformulation; independent
audit requested. The signed dilation criterion and the unrestricted target
remain open. This is not an arbitrary-prior estimate with a favorable sign
assigned to the dilation.

The observation-wise Fenchel inequality in NEX31 can lose information by
optimizing the receiving field value separately for each output. In the
actual experiment there is one receiving value at each fixed physical mark.
It is shared by all outputs and all prospective horizons. Keeping that
constraint gives the following exact decomposition, including the truncated
exponential's additive defect.

## 1. A scalar identity with no probabilistic assumptions

Fix `k>0`, `g` real, `b=exp(-kg)`, and

\[
 \psi(Y)=(e^{-kY}-b)_+.
\]

At a live sender `Y<g`, use `psi_Y=-k(psi+b)`. The same formula below is
valid at a kink with any fixed legitimate subgradient. For `R>0` and an
arbitrary real receiving value `Y'`, define the exact NEX remainder

\[
 F(R;Y,Y')=R\psi(Y')-\psi(Y)-\psi_Y(Y)(Y'-Y)
       -\psi(Y)\log R+b(R-1-\log R)\ge0.                 \tag{JFR1}
\]

Let `a(do)` be a nonnegative finite observation measure with total mass
`A>0`. Let `R(o)>0`, and suppose

\[
 B=\int R\,da\in(0,\infty),\qquad
 C=\int\log R\,da\in\mathbb R.
\]

Then, with `m=B/A`,

\[
 \boxed{\quad
 \int F(R(o);Y,Y')\,a(do)
 =A F(m;Y,Y')+(\psi(Y)+b)J,
 \qquad J=A\log(B/A)-C\ge0.
 \quad}                                                   \tag{JFR2}
\]

Every occurrence of `Y'` is the same value. To verify the equality, expand
the left side as

\[
 B\psi(Y')-A\psi(Y)-A\psi_Y(Y)(Y'-Y)
       -(\psi(Y)+b)C+b(B-A),
\]

and subtract `A F(B/A;Y,Y')`. The result is exactly the second term in
JFR2. Jensen's inequality for `log` gives `J>=0`.

Thus both terms on the right side of JFR2 are nonnegative. In particular

\[
 \int F(R;Y,Y')\,da\ge(\psi+b)J.                         \tag{JFR3}
\]

If `A=0`, the original weighted integral is zero and the terms are defined
by that zero contribution. Infinite nonnegative remainders can be handled
by a finite observation restriction followed by the applicable monotone or
Fatou limit; no undefined difference of infinite logarithmic terms is
asserted.

For a pure exponential `h(Y)=exp(-kY)`, put `b=0` and

\[
 F_0(R;Y,Y')=h(Y)\varphi(\log R-k(Y'-Y)),\qquad
 \varphi(u)=e^u-1-u.
\]

The identity becomes

\[
 \int h\varphi(\log R-k\Delta Y)\,da
 =Ah\varphi(\log m-k\Delta Y)+hJ.                       \tag{JFR4}
\]

For this untruncated case the infimum over the common real value `Delta Y`
is exactly `hJ`, attained at `k Delta Y=log m`. Hence JFR3 is the precise
gain from forbidding separate output-wise choices of the actual receiver.
It is not an assertion that the genuine field attains that minimizer.

## 2. Exact application to the actual NEX/NWB observation family

Fix a physical time `t`, an actual source phase `z=(x,v)`, and original
color `i`. Work first at a fixed classical index, a positive age floor
`r_f`, and finite physical mark annuli. Let

\[
 \mathcal I_t=[T_1,T_2]\cap[t+r_f,H],\quad r=T-t,
 \Xi_r(z)=(x+rv,v).
\]

Use the actual population derivatives `beta_i^T(t,y)` from NEX31 v2 or
NWB31. They depend on the current original populations and the output;
they do not depend on which latent source `z` is being integrated. No
decision, prior, or law is refitted at a receiving mark. Put

\[
 da_i^{t,z}(T,y)
   =r^{-\gamma}\beta_i^T(t,y)
                G_r(y-\Xi_r(z))\,dy\,dT,                 \tag{JFR5}
\]

\[
 H_i(t,z)=\int da_i^{t,z},\qquad
 R_w(T,y)=\frac{G_r(y-\Xi_r(z+(0,w)))}
                    {G_r(y-\Xi_r(z))}.                  \tag{JFR6}
\]

The receiver is `Y_i'=Y_i(t,z+(0,w))` for every output and horizon. The
row `c_i(t,z,w)` also is the one actual row, independent of those auxiliary
variables. Consequently

\[
 B_i(t,z,w)=\int R_w\,da_i^{t,z}=H_i(t,z+(0,w)),          \tag{JFR7}
\]

and JFR2 applies with

\[
 J_i(t,z,w)=H_i(t,z)
       \log\frac{H_i(t,z+(0,w))}{H_i(t,z)}
          -\int\log R_w\,da_i^{t,z}\ge0.                 \tag{JFR8}
\]

Thus the full horizon/output average of the actual mark reserve splits
exactly into

\[
 \begin{aligned}
 &H_i(t,z)\int F\left(
       \frac{H_i(t,z+(0,w))}{H_i(t,z)};Y_i,Y_i'\right)
                      c_i(t,z,w)\nu(dw)\\
 &\hspace{8mm}+(\psi_i+b)\int J_i(t,z,w)c_i(t,z,w)\nu(dw).
 \end{aligned}                                           \tag{JFR9}
\]

The source-drift reserve averages to
`k(psi_i+b) R_native(t,z) H_i(t,z)`. Each term is on the same actual
source measure and actual receiving mark as the original ledger.

For the fast kernels and fixed classical stages in NEX/NWB, the positive
age floor, smooth kernels, bounded source field, and bounded population
derivatives justify the finite observation integrals and the limits from
bounded output sets. Their full-mark logarithmic majorants have quadratic
small-mark behavior and large-mark growth `|w|^a`, with `a<sigma`.
The nonnegative remainders in JFR9 pass to all marks by Tonelli/Fatou.
This does not bypass any of the separately required classical or true-exit
limits in the parent ledger.

## 3. The exact covariance visible at small marks

Normalize `pi=da/H`. At a fixed smooth finite-stage source define the
actual physical-direction observation score

\[
 \xi(T,y)=-D_r^T\nabla_Y\log G_r(y-\Xi_r(z)),
 \qquad D_r=(rI,I)^T.
\]

Then `log R_w=xi dot w+O(|w|^2)`. Under the finite-stage integrable
derivative bounds, Taylor expansion of
`log E_pi exp(log R_w)-E_pi log R_w` yields

\[
 J_i(t,z,w)=\frac{H_i(t,z)}2\,
      w^T\operatorname{Cov}_{\pi}(\xi)w+o(|w|^2).
                                                               \tag{JFR10}
\]

The conditional covariance decomposition gives

\[
 \operatorname{Cov}_{\pi}(\xi)
 =\mathbb E_{\pi}\operatorname{Cov}(\xi\mid T)
       +\operatorname{Cov}_{\pi}(\mathbb E[\xi\mid T]).   \tag{JFR11}
\]

The second positive term is the additional restriction from one receiver
shared across horizons. This expansion identifies a candidate coercive
quantity; it is not a bound for all physical marks and does not establish
that either covariance pays the entire compatible dilation.

## 4. No double spending of the Jensen gain

Before replacing the actual logarithmic kernel generator by the adverse
clock `-gamma/r`, the complete output-wise mark expression is

\[
 \psi\log R-b(R-1-\log R)+F(R;Y,Y').
\]

Its aggregate is exactly

\[
 H\left[\psi\log m-b(m-1-\log m)+F(m;Y,Y')\right].       \tag{JFR12}
\]

Indeed the observation logarithmic terms cancel the matching part of
`(psi+b)J` in JFR2. There are therefore two legitimate ledgers: retain
the old observation clock and the explicit nonnegative Jensen reserve;
or retain the exact backprojected logarithmic generator together with
its backprojected Fenchel remainder. One cannot use both improvements
while charging the same Jensen term twice.

The shape-dilation term remains

\[
 \sum_i\int\psi_i(t,z)\mu_{i,t}(dz)
   \int_{\mathcal I_t}\!r^{-\gamma}\int
       \beta_i^T(t,y)\partial_r^{\rm shape}
             G_r(y-\Xi_r(z))\,dy\,dT.                    \tag{JFR13}
\]

It is not the derivative of `H_i` with the output multiplier omitted.
The multipliers depend on the actual populations and on the horizon;
their time/age derivatives, if introduced, must be retained. JFR2 alone
does not give JFR13 a sign and does not close NEX26 or NWB9.

## 5. Sources, distinction and next test

- NEX31 v2: `native_truncated_exponential_full_mark_ledger.md`, frozen
  blob `e8a992132cb017d23a6b8964dc206e2e3069eff5`; full receiver remainder
  NEX4--5 and actual-law/horizon convention.
- Independent NEX audit: `../audits/alternative_audit_truncated_exponential_full_mark_v2.md`,
  blob `a70bc0385d1a1b4d87f81e4d290ecd9f6ec606d7`.
- NWB31 v1: `native_weighted_brier_compatible_exponential_current.md`,
  blob `56e5a7abd02430d8fe7b1b2e9c7132370c17b117`, then under audit;
  its bounded explicit derivatives and compatible Gramian are optional
  inputs to the abstract identity.
- Inherited logarithmic/Fenchel and backprojection methods are credited
  in FNH30, FGH30 and the earlier native posterior notes. The present
  contribution is the exact shared-receiver decomposition for this
  current, not a claim to invent Jensen's inequality or log-sum algebra.

Next executable test: compare JFR9--11 with JFR13 using the actual
compatible mark direction, retaining the sender curvature reserve and
all current population multipliers. A countertest must respect the
common receiving field across every output/horizon; a pointwise choice
depending on the auxiliary output does not test this stronger ledger.
