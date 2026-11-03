# Finite annular law perturbations preserve the exact original sharp profile

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: conditional auxiliary invariance theorem; independent audit requested.

Given an ALREADY EXISTING original-profile martingale realization, this
constructs other actual full-row laws retaining that exact profile and
its initial joint labels. The perturbations can be invisible to the
profile and its pointwise jump energy while their quadratic distance
from a specified reference is arbitrarily large. The MRP near-range
bounds reprove the sharp fidelity budgets under the new laws.

No sharp failure family is asserted to exist. The theorem is conditional
on such a supplied realization. It does not establish failure of the
target or rule out choosing a new reference after seeing the new row.

## PPL1. Supplied actual law and exact profile

Fix d>=1, 0<sigma<2 and a finite horizon [0,T]. Write
\[
 \nu(dw)=|w|^{-d-\sigma}dw.
\]
Suppose a supplied actual law P has continuous kinetic position X,
cadlag velocity V, no continuous velocity martingale, zero
symmetric-truncation drift, and actual predictable increment-even row
\[
                  \lambda\le a_t(\omega,w)\le\Lambda .
 \tag{PPL1}
\]
The spatial transport may be X'=V or its reflected convention.
The filtration retains an initial binary label I.

Let U(t,x,v) be a FIXED continuous deterministic profile such that
\[
                     M_t=U(t,X_t,V_t)
\]
is a true square-integrable P-martingale. The jump of M at an
actual velocity mark w is its literal receiving difference
\[
 \Delta_wU(t,X_t,V_{t-})
       =U(t,X_t,V_{t-}+w)-U(t,X_t,V_{t-}).
 \tag{PPL2}
\]
M may have a continuous martingale part; no assertion to the
contrary is needed.

For the uniform fidelity conclusion PPL6, assume precisely the
following MRP-type range data, uniformly over the sharp parameter
0<alpha<=alpha0<beta/4, where 0<beta<min(1,sigma):
\[
 |U(t,z)|\le C_T(1+|z|)^\alpha,
\]
\[
 \operatorname{dist}(U(t,z),[0,1])
 \le C_T\alpha[1+\log(2+|z|)](2+|z|)^\alpha,
 \tag{PPL3}
\]
\[
 E|Z_0|^\beta\le C_{\rm init},\qquad
                    E|U(0,Z_0)-I|\le D\alpha .
 \tag{PPL4}
\]
These are hypotheses on the supplied exact profile and initial
joint law, not conclusions drawn from a changed posterior.

## PPL2. A Borel nullspace at every physical receiver

Let
\[
 \mathcal A_n=\{2^{-n-1}<|w|\le2^{-n}\}.
\]
Divide each annulus into three deterministic even radial shells
of equal nu mass. For f_1=U and f_2=U^2, define the two row vectors
\[
 B_{m,n,j}(t,z)=\int_{\mathcal A_{n,j}}
     [f_m(t,x,v+w)-f_m(t,x,v)]\nu(dw),
 \quad m=1,2,\quad j=1,2,3.
 \tag{PPL5}
\]
The shells are even, so each entry is also one half the integral
of the symmetric second difference. Every annulus has finite
nu mass, and U is continuous; the entries are continuous in (t,z)
on each fixed compact.

Choose a Borel vector h_n(t,z) in the common nullspace of the
two rows, normalized by ||h_n||_infinity=1. An explicit construction
works even though the entries need not be positive:

* If the cross product of the two rows is nonzero, normalize it.
* Otherwise choose the first nonzero row B. Choose its first
  nonzero coordinate j and the first different coordinate k.
  The vector having coordinates h_j=-B_k, h_k=B_j and the
  remaining coordinate zero is nonzero and perpendicular to B.
  Normalize it by its infinity norm. The other row is parallel
  to B and is annihilated too.
* If both rows vanish, take the first coordinate vector.

All case sets and formulas are Borel. Put H_n(t,z,w)=h_{n,j}(t,z)
on shell j and zero off annulus n. It is even in w, bounded by
one, and satisfies
\[
 \int_{\mathcal A_n}H_n\Delta_wU\,d\nu=0,\qquad
 \int_{\mathcal A_n}H_n\Delta_w(U^2)\,d\nu=0,
 \tag{PPL6}
\]
\[
 \int_{\mathcal A_n}|H_n|^2d\nu
                            \ge\nu(\mathcal A_n)/3.
 \tag{PPL7}
\]
Subtracting twice U times the first identity from the second gives
\[
             \int_{\mathcal A_n}H_n|\Delta_wU|^2d\nu=0.
 \tag{PPL8}
\]
These identities concern the TRUE receiving values of the exact
continuous original U. No differentiation of U or substitute
smooth profile has entered.

## PPL3. Finite-annulus Girsanov realizes the new row

Fix a finite N and 0<epsilon<=lambda/2. Choose arbitrary predictable
scalars xi_{n,t} in [-1,1]. Define
\[
 \delta a_t(w)=\epsilon\sum_{n=0}^{N-1}
       \xi_{n,t}H_n(t,X_t,V_{t-},w),\qquad
                         a'_t=a_t+\delta a_t.
 \tag{PPL9}
\]
Then a' is predictable and even, and obeys
\[
                 \lambda/2\le a'_t\le\Lambda+\lambda/2.
 \tag{PPL10}
\]
If retaining the original numerical bounds is desired, it suffices
that the supplied row have the corresponding epsilon margin.
The theorem otherwise uses the displayed fixed enlarged bounds,
uniformly in N and alpha.

Let N^V be the actual velocity jump measure and put
\[
 \theta_t(w)=\delta a_t(w)/a_t(w),\qquad
 Z_t=\mathcal E\!\left(
      \int_0^t\!\int\theta_s(w)
                [N^V(ds,dw)-a_s(w)\nu(dw)ds]\right).
 \tag{PPL11}
\]
Here theta is supported on the finite-measure annulus union and
|theta|<=1/2. Its integrated squared compensator has a finite
DETERMINISTIC bound, although that bound grows with N. The usual
bounded-jump exponential moment calculation, or the finite-clock
argument in QAC/QGS, makes Z a strictly positive true martingale
on [0,T]. In particular E[Z_T|F_0]=1.

Define Q by dQ=Z_T dP. Under Q the actual jump compensator is
a'_t(w)nu(dw)dt. The drift correction for the canonical velocity
truncation is
\[
 \int_{|w|\le1}w\,\delta a_t(w)\nu(dw)=0,
\]
an absolutely finite odd integral on these finite annuli. The
velocity retains zero symmetric-truncation drift and no continuous
martingale part; X retains its original pathwise transport.
The joint INITIAL law of (Z_0,I) is unchanged. No path is relabeled,
and no source POSTfuture is replaced.

This construction uses only the supplied actual law, so no
well-posedness theorem for the modified Borel kernel is required.
If the supplied row and the chosen xi are Borel state functions,
a' is a Borel state kernel as well.

## PPL4. The exact profile remains a martingale

The Girsanov correction to M is its predictable covariation with
Z, divided by Z_-. The continuous part contributes zero because
Z is purely discontinuous. Its jump contribution is
\[
 Z_{t-}^{-1}d\langle M,Z\rangle_t
 =\int\Delta_wU(t,X_t,V_{t-})
                         \delta a_t(w)\nu(dw)dt=0
 \tag{PPL12}
\]
by PPL6, annulus by annulus. Localization justifies this calculation
before any global moment assertion. Therefore the SAME process
M_t=U(t,X_t,V_t) is a Q-local martingale.

Under PPL3--4 it is a true square-integrable Q-martingale. Indeed the
new full stable upper bound gives the usual uniform beta moment
of sup_{t<=T}|Z_t| under Q. The unchanged growth bound and
4alpha<beta give a uniform fourth-moment bound for the profile
supremum. Localized martingales are consequently uniformly
integrable, and their squares are uniformly integrable. The
argument uses Q's actual characteristics directly; it does not
multiply an old fidelity estimate by a large likelihood norm.

The pointwise original jump-energy integrand is also preserved:
\[
 \int|\Delta_wU|^2a'_t(w)\nu(dw)
                  =\int|\Delta_wU|^2a_t(w)\nu(dw).
 \tag{PPL13}
\]
The difference is the finite-annulus quantity PPL8. Equality is
understood as equality of extended nonnegative integrals if a
full-row value is infinite; it is finite Q dt-almost everywhere
once the martingale energy bound below is applied. Equality of
the pointwise integrands does NOT by itself equate their expected
integrals under different laws.

For a classical supplied solution, PPL6 additionally says directly
that its literal PDE generator is unchanged. For the continuous
MRP profile, PPL12 is the required actual martingale argument;
no unavailable pointwise classical generator is assumed.

## PPL5. Specified-reference action can be made large on every path

Let \bar a_t(w) be a PREASSIGNED bounded predictable reference
coefficient, specified as a functional on the original filtered
space before choosing the perturbation. An incoming-known additive
reference is a particular allowed case.

For each annulus define the predictable scalar
\[
 c_{n,t}=\int_{\mathcal A_n}
          [a_t(w)-\bar a_t(w)]
                H_n(t,X_t,V_{t-},w)\nu(dw),
 \quad
 \xi_{n,t}=\operatorname{sgn}_+(c_{n,t}).
\]
The integrals are finite because the annulus has finite mass.
Then, pathwise and for every retained time,
\[
 \int_{\mathcal A_n}|a'_t-\bar a_t|^2d\nu
 =\int_{\mathcal A_n}|a_t-\bar a_t|^2d\nu
       +2\epsilon|c_{n,t}|+\epsilon^2\int_{\mathcal A_n}H_n^2d\nu
 \ge\epsilon^2\nu(\mathcal A_n)/3.
\]
Consequently, under the newly constructed actual law Q as well,
\[
 \boxed{\quad
 \int_0^T\!\int|a'_t-\bar a_t|^2\nu(dw)dt
 \ge
 \frac{\epsilon^2T|\mathbb S^{d-1}|}{3\sigma}
                         (2^{N\sigma}-1)
 \quad\hbox{almost surely}. \quad}                   \tag{PPL14}
\]
If the reference and new row stay in fixed positive bounds,
normalizing the action by either coefficient changes only a
fixed constant. The new law and the profile budgets below have
structural constants independent of N.

The quantifiers are material: for each specified reference and
finite N, a compatible profile-preserving perturbation is built.
This does NOT exclude a different reference chosen after the
new row is known. PFR's separate explicit sign-feedback example
does exclude every single initial additive reference in its
one-color scope; no such stronger optimization statement is
silently imported into PPL14.

## PPL6. MRP's two-anchor budgets are structurally re-established

Under Q, the unchanged PPL3 and the new actual beta-moment bound give
\[
 \sup_{t\le T}E_Q\operatorname{dist}(M_t,[0,1])
       \le C\alpha,\qquad
 \sup_{t\le T}E_Q\operatorname{dist}(M_t,[0,1])^2
       \le C\alpha^2.
 \tag{PPL15}
\]
The constants are independent of N. The logarithm is absorbed
by a fixed spare beta power, exactly as in MRP5.

Since r^2-r is at most dist(r,[0,1])+dist(r,[0,1])^2,
martingality and the unchanged initial joint law give
\[
 E_Q(M_T^2-M_0^2)
 \le E(M_0-M_0^2)+C\alpha
 \le E|M_0-I|+C\alpha\le C\alpha.
 \tag{PPL16}
\]
The actual squared jump integral is bounded by the full martingale
bracket, including any possible continuous part. Therefore
\[
 E_Q\int_0^T\!\int|\Delta_wU(t,Z_{t-})|^2
                              a'_t(w)\nu(dw)dt\le C\alpha.
 \tag{PPL17}
\]
For b=clip_[0,1]U, the initial-label martingale identity and PPL15
also yield
\[
 \sup_{t\le T}E_Q|b(t,Z_t)-I|\le C\alpha,\qquad
 \sup_{t\le T}E_Q|M_t-I|\le C\alpha.
 \tag{PPL18}
\]
The initial squared error is O(alpha): the clipped squared error
is at most its absolute binary error, and the initial overshoot
square is O(alpha^2). The martingale increment identity then gives
\[
                \sup_{t\le T}E_Q|M_t-I|^2\le C\alpha.
 \tag{PPL19}
\]
All these estimates retain balanced labels, anchor initializations
and the EXACT same-time profile modulus whenever those were
present in the supplied realization.

Thus the uniform near-range and initial two-anchor premises do
not by themselves remove profile-invisible annular row freedom.
This statement is conditional on those premises and on the
supplied martingale realization; it does not manufacture them.

## PPL7. Scope of the new obstruction to an action-based deduction

For an existing sharp-profile realization, finite annular changes
can preserve its exact continuous profile, every initial mark and
the structural fidelity/energy budgets, while making discrepancy
from any preassigned reference arbitrarily large. The proof remains
valid when the original profile is continuous rather than classical.

Accordingly an unweighted action estimate cannot be inferred only
from those invariant profile data for all compatible rows. A
successful comparison must either select references using the
otherwise invisible row information, use profile-sensitive costs,
or add a premise that excludes this freedom. The theorem does not
rule out any such mechanism and does not establish an exact-target
counterexample.

Sources read completely:
MRP, sharp_profile_relaxed_martingale_realization_20261027a.md,
24bf43568433987c8b6f000bae1ca60d227d8b25;
PIR, 8141f5ce89603d1734f8eec1b6cdd90e7a02cca1;
QAC, root_quadratic_row_action_absolute_continuity.md,
2a98c340aaf79e3daba612cc45794f5bede2e937.
The finite-annulus density uses only QAC's elementary bounded-clock
exponential argument, not its full infinite-action conclusions.
