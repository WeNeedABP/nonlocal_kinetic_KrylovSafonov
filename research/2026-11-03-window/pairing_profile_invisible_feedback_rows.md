# Actual state feedback can be invisible to a classical profile and its bracket

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete auxiliary calibration; independent audit requested.

This strengthens PIR's additive calibration to actual bounded Borel
STATE-dependent rows. Finite annular thinning constructs each process
explicitly. A fixed nonconstant classical profile and its first two
martingale moments are unchanged, while the expected quadratic action
against EVERY incoming-known additive reference grows without bound.
The retained label is one-color. This is not a normalized two-anchor
counterexample or a negation of the repository target.

The annular two-frequency construction is inherited from
communication_profile_invisible_row_action.md, frozen blob
8141f5ce89603d1734f8eec1b6cdd90e7a02cca1, read and independently
audited in pairing_audit_profile_invisible_action.md. The feedback
realization, conditional moment closure and optimized-reference lower
bound below are new.

## PFR1. Fixed profile and annular nullspace

Work in one dimension, at arbitrary 0<sigma<2. Fix a0>eta>0,
a final time T>0, k>0 and a profile amplitude 0<epsilon<=1.
Use
\[
 \nu(dw)=|w|^{-1-\sigma}dw,\qquad
 c_\sigma=\int(1-\cos w)\nu(dw),
\]
\[
 U(t,x,v)=\frac{\epsilon}{2}
 \left[1+A(T-t)\cos\bigl(kx+k(T-t)v\bigr)\right],
 \quad
 A(h)=\exp\!\left[-\frac{a_0c_\sigma k^\sigma h^{1+\sigma}}
                         {1+\sigma}\right].
 \tag{PFR1}
\]
This is the same bounded classical backward profile as PIR.
Put ell_t=k(T-t).

For each n>=0 let
\[
 \mathcal A_n=\{2^{-n-1}<|w|\le2^{-n}\}.
\]
PIR3 constructs a deterministic Borel even function H_t on each
annulus, bounded in absolute value by one, such that
\[
 \int_{\mathcal A_n}H_t(w)(1-\cos(m\ell_t w))\nu(dw)=0,
 \quad m=1,2,
 \tag{PFR2}
\]
and
\[
 \int_{\mathcal A_n}|H_t(w)|^2\nu(dw)
                    \ge\frac13\nu(\mathcal A_n).
 \tag{PFR3}
\]
Concretely, divide each annulus into three even shells of equal
nu mass, and choose a unit-infinity-norm vector in the nullspace
of their two frequency-integral rows. The cross-product and
zero-cross-product formulas in PIR3 are explicit Borel selections.
No continuity of H in t or w is assumed.

For a finite N write
\[
 \mathcal A^{(N)}=\bigcup_{n=0}^{N-1}\mathcal A_n
                =\{2^{-N}<|w|\le1\}.
\]
Let xi_n(t,x,v) be arbitrary Borel functions with |xi_n|<=1.
Define the literal full row
\[
 a^{(N)}(t,x,v,w)
 =a_0+\eta\sum_{n=0}^{N-1}
              \xi_n(t,x,v)H_t(w)1_{\mathcal A_n}(w).
 \tag{PFR4}
\]
It is Borel in all variables, even in the increment w, and obeys
the fixed full stable bounds
\[
                  a_0-\eta\le a^{(N)}\le a_0+\eta .
\]
Thus its physical generator is exactly in the row class of the
target, with no source--receiver symmetry imposed.

The same argument below permits bounded predictable full-history
xi_n in an actual realization. The state-dependent subclass PFR4
is enough for the optimized-reference example in PFR5.

## PFR2. Direct existence without a feedback compactness premise

For each FIXED finite N, use the additive baseline coefficient
\[
 a_{\mathrm{base},N}(w)=a_0-\eta1_{\mathcal A^{(N)}}(w).
\]
It is positive, even, and stable-comparable. Construct its additive
pure-jump velocity process directly, with canonical truncation and
zero symmetric drift. Independently generate candidate marks on
the finite annulus set with deterministic measure
\[
             2\eta\,dt\,1_{\mathcal A^{(N)}}(w)\nu(dw),
\]
and an independent uniform acceptance coordinate for each candidate.

There are finitely many candidates on every bounded time interval.
Between them, run the additive baseline increments and integrate
X'=V. At a candidate (t,w) in annulus n, accept that physical
velocity jump precisely when its uniform coordinate is at most
\[
       \frac{1+\xi_n(t,X_t,V_{t-})H_t(w)}2.
 \tag{PFR5}
\]
This is a predictable rule: X is continuous and the incoming velocity
is V_{t-}. Recursive construction over finitely many candidate times
is measurable, even when xi_n is only Borel. The compensated accepted
mark measure has density
\[
 \eta[1+\xi_n(t,X_t,V_{t-})H_t(w)]1_{\mathcal A_n}(w)\nu(dw)dt.
\]
Adding it to the baseline yields exactly PFR4.

Each accepted row is even in w. Its finite-annulus first moment is
therefore zero, so introducing the actual accepted finite jumps
without a compensating deterministic drift preserves the required
zero symmetric-truncation drift. There is no continuous velocity
martingale. This gives an actual original full-row kinetic law for
every finite N, without solving or taking a limit of arbitrary
Borel-feedback martingale problems.

No infinite-N arbitrary-feedback existence conclusion is needed or
claimed here.

## PFR3. Exact generator and conditional two-mode closure

At fixed (t,x,v), xi_n is independent of the integration variable w.
Thus PFR2 annihilates the perturbation in BOTH generators:
\[
 L_{a^{(N)}}U=L_{a_0}U,\qquad
 L_{a^{(N)}}(U^2)=L_{a_0}(U^2).
 \tag{PFR6}
\]
The second identity uses that U^2 has velocity frequencies
0, plus or minus ell_t, and plus or minus 2ell_t. The sine and
canonical linear terms vanish by increment evenness.

It follows pointwise that
\[
 (\partial_t+v\partial_x+L_{a^{(N)}})U=0,
 \qquad
 \Gamma_{a^{(N)}}U=\Gamma_{a_0}U.
 \tag{PFR7}
\]
Hence M_t=U(t,X_t,V_t) is a bounded true martingale under the
actual feedback law, with its literal original receiving energy.

More is true than the generator identity alone. Set
\[
 Z_t=X_t+(T-t)V_t,\qquad
 F_m(t)=e^{imkZ_t},\quad m=1,2.
\]
The exact focal differential is dZ_t=(T-t)dV_t. By PFR2 the
generator of F_m, INCLUDING the actual feedback, is
\[
 dF_m(t)=-b_m(t)F_m(t)\,dt+d\mathcal M_m(t),\qquad
 b_m(t)=a_0c_\sigma |mk|^\sigma(T-t)^\sigma.
 \tag{PFR8}
\]
The drift coefficient is deterministic. Multiplying by
exp(integral_0^t b_m) gives a bounded-on-[0,T] true complex
martingale, by the bounded-test jump formula and localization.
For EVERY actual incoming stopping time S and deterministic
t>=S within the retained horizon, this yields
\[
 E[F_m(t)\mid\mathcal F_S]
 =F_m(S)\exp\!\left[-\int_S^t b_m(r)\,dr\right].
 \tag{PFR9}
\]
The usual eventwise reading t>=S, or a fixed deterministic S,
avoids any ambiguity about random time ranges.

Therefore the first two moments of M at every time are exactly
those under the additive baseline a0 with the SAME initial phase
law. In fact their conditional transition formulas given the
current focal phase are unchanged. This uses the closed deterministic
mode equations, not independence of the feedback increments.

In particular, under a fixed common initial phase law,
\[
 E[M_t^{(N)}]=E[M_t^{(0)}],\qquad
 E[(M_t^{(N)})^2]=E[(M_t^{(0)})^2],
 \tag{PFR10}
\]
\[
 E[M^{(N)}]_t
 =E[(M_t^{(0)})^2]-E[(M_0^{(0)})^2]
 =E[M^{(0)}]_t.
 \tag{PFR11}
\]
The bracket integrand agrees pointwise by PFR7; the expected
integrated bracket agrees by PFR10. The random bracket law and
the complete martingale path law need not agree.

For the immutable label I=0, all ordinary-time squared profile
fidelities agree exactly, and
\[
 E|M_T^{(N)}-I|^2\le\epsilon^2,\qquad
                         E[M^{(N)}]_T\le\epsilon^2. \tag{PFR12}
\]
The construction remains a one-color calibration.

## PFR4. Arbitrarily large action to the specified constant reference

If |xi_n(t,X_t,V_{t-})|=1 on a time interval J, PFR3 gives pathwise
\[
 \int_J\!\int|a^{(N)}_t(w)-a_0|^2\nu(dw)dt
 \ge\frac{\eta^2|J|}{3}\nu(\mathcal A^{(N)})
 =\frac{2\eta^2|J|}{3\sigma}(2^{N\sigma}-1).
 \tag{PFR13}
\]
The upper bound has the same expression without 1/3. Normalizing
the integrand by a_t or a0 changes only fixed ellipticity constants.

This already strengthens PIR to arbitrary finite-annular state
feedback. The next argument also rules out repairing this particular
calibration by choosing a better SINGLE incoming-known additive row.

## PFR5. A state feedback with large expected action to every initial reference

Fix deterministic initial phase (X0,V0)=(0,0), a time s in (0,T),
and use the SAME feedback for all annuli:
\[
 \xi_n(t,x,v)=
 \begin{cases}
  0,&0\le t\le s,\\
  \operatorname{sgn}_+(v),&s<t\le T,
 \end{cases}
 \qquad
 \operatorname{sgn}_+(v)=
 \begin{cases}1,&v\ge0,\\-1,&v<0.\end{cases}
 \tag{PFR14}
\]
This is Borel state feedback of the form PFR4. Up to s the actual
row is exactly a0, so V_s is the nondegenerate symmetric stable
increment of that row, independently of N.

Choose R>0 and put
\[
                p_0=P(V_s>2R)=P(V_s<-2R)>0.
\]
The fixed upper row a0+eta gives, after the ACTUAL history at s,
\[
 P\!\left(\sup_{s\le r\le s+\delta}|V_r-V_s|\ge R
                          \,\middle|\,\mathcal F_s\right)
                          \le C\delta R^{-\sigma}.
 \tag{PFR15}
\]
Choose a fixed delta>0, independent of N, with
s+delta<=T and C delta R^(-sigma)<=p0/2. At every deterministic
t in (s,s+delta),
\[
 P(V_t>R)\ge p_0/2,\qquad P(V_t<-R)\ge p_0/2.
 \tag{PFR16}
\]
The deterministic-time PREvelocity has the same law, since the
actual jump compensator has no time atoms. Thus for
xi_t=sgn_+(V_{t-}),
\[
                   \operatorname{Var}(\xi_t)\ge p_0^2. \tag{PFR17}
\]

Let \bar a(t,w) be ANY deterministic measurable additive reference,
chosen from the incoming information at time zero. Its mark and time
dependence are unrestricted; assume only that the action below is
defined, allowing +infinity. Pointwise conditional least-squares
minimization gives
\[
 E|a_t^{(N)}(w)-\bar a(t,w)|^2
 \ge\operatorname{Var}(a_t^{(N)}(w))
 =\eta^2 H_t(w)^2\operatorname{Var}(\xi_t),
 \quad w\in\mathcal A^{(N)}.
 \tag{PFR18}
\]
Tonelli, PFR3 and PFR17 therefore prove the UNIFORM lower bound
\[
 \boxed{\quad
 \inf_{\bar a\ {\rm incoming\!-\!known\ additive}}
 E\int_s^{s+\delta}\!\int
       |a_t^{(N)}(w)-\bar a(t,w)|^2\nu(dw)dt
 \ge
 \frac{2\eta^2 p_0^2\delta}{3\sigma}(2^{N\sigma}-1).
 \quad}                                                   \tag{PFR19}
\]
For the deterministic initial history used here, incoming-known means
deterministic. Independent initial randomization of the reference
does not improve the lower bound: condition on that independent
randomization and repeat PFR18. If the reference is required to stay
in fixed ellipticity bounds, its normalized quadratic action has the
same lower bound up to a fixed constant.

This is an expected-action statement against an initial forecast
of the additive row. A reference allowed to inspect the FUTURE
feedback is not incoming-known and is not covered by PFR19.
Nor does PFR19 rule out restarting a comparison at selected later
histories with its own separately paid cost.

## PFR6. What is established and what remains

For every finite N there is an explicitly constructed deterministic
Borel state-dependent row in the exact even stable-comparable class.
One fixed nonconstant classical profile solves its equation, its
pointwise original receiving energy is unchanged, and the first two
actual martingale moments and expected bracket are unchanged.

Nevertheless even the best single additive row forecast from the
initial information has expected quadratic discrepancy growing like
2^(N sigma). Thus these profile data alone cannot pay that global
unweighted reference action. A fixed-profile generator cancellation
can hide arbitrarily much genuine microscopic feedback.

The example does not have balanced separated labels, a normalized
sharp oscillation, or failure of structural regularity. It does not
exclude comparison methods using profile-sensitive cancellations,
later restarts, or some additional two-anchor premise. Its role is
to identify which missing premise a proposed action-based closure
must actually use.
