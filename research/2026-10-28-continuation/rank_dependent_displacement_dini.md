# Dini label recovery under dependent and ballistic displacements

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: proved extension of LDB; independent audit requested.
This is a statement about observations of one tagged finite measure,
not a density theorem or a change of the actual martingale law.

## DDD1. An arbitrary dependent displacement with an integrable envelope

Let m be a finite measure on J x Omega, with observed physical time t,
binary label I(t,omega), and spatial state X(t,omega). Its tagged spatial
pushforwards nu_i satisfy LDB1's all-same-time-subcouplings logarithmic
budget C_L. Write M=m(J x Omega). Let A_h(t,omega), 0<h<1, be a jointly
measurable family of R^d-valued variables such that

    |A_h(t,omega)|_1 <= A_*(t,omega) for every h,
    int log(2+A_*) dm < infinity.                           (DDD1.1)

There is NO independence requirement. A_h may depend on the label, the
original state, the entire past, the entire future, and extra randomness
already included in Omega. Fix beta>0 and observe

    Y_h=X+h^beta A_h.

Let R_dep(h) be the total common mass of the two tagged laws of (t,Y_h),
equivalently their unnormalized minimum binary classification error.
Then

    int_0^1 R_dep(h) dh/h
       <= C_(d,beta) [C_L+M+int log(2+A_*) dm].              (DDD1.2)

The same bound holds uniformly over all families with a given envelope
and prior. No spatial density of the original or observed laws is
required, and time is not blurred. The standard Borel observation space
ensures measurability of the common mass as a function of h; alternatively
it follows from the countable-algebra formula for total variation.

Proof. First beta=1. For the level-n shifted dyadic grid from LDB2, let
the original cell-majority label be the classifier of the observation
Y_h. If X,Y_h lie in the same cell, its error is bounded by the original
minority mass. Averaging over the grid shift theta, the boundary
crossing probability for each fixed pair x,y is at most
min(1,2^n |x-y|_1). This deterministic pair estimate requires no
independence of x and y. Consequently, for
h in (4^(-(n+1)),4^(-n)],

    R_dep(h) <= int_([0,1)^d) E_n(theta)dtheta
                             + int min(1,2^(-n)A_*) dm.     (DDD1.3)

Sum over n after integrating dh/h. The first term is paid by LDB2.4;
the second is paid by

    sum_(n>=0) min(1,2^(-n)a) <= C log(2+a).

This proves (DDD1.2) for beta=1. For general beta substitute r=h^beta
and use the same envelope for the reindexed family A_(r^(1/beta)).

## DDD2. Ballistic maps for the actual weighted law

Use the original actual occupation prior

    dm(t,omega)=1_J(t) W(V_t(omega)) dt dP(omega),
    W(v)=(1+|v|)^(-d-sigma),

and the actual immutable I. SCL2 supplies the logarithmic budget. For
the ballistic observation Y_h=X_t+h V_t, take A_h=V_t and A_*=|V_t|_1.
The elementary function

    W(v) log(2+|v|_1)

is bounded on R^d. Thus (DDD1.1) holds WITHOUT a moment assumption on
V or bounded-velocity localization, and

    int_0^1 Risk_m(I | t, X_t+h V_t) dh/h < infinity.       (DDD2.1)

Replacing hV_t by any h-dependent displacement bounded in norm by
C h(1+|V_t|) gives the same conclusion. For alive laws restricted to
|V_t|<=B, the unweighted version follows directly from LDB4 domination
and the deterministic envelope B. This does not remove W from the
unrestricted full-velocity prior.

No semigroup monotonicity is asserted for R_dep(h): different h may use
unrelated dependent maps. Therefore the full-limit o(1/log(1/h))
conclusion of DLC1 cannot be imported merely from (DDD1.2). Its Dini
tail still vanishes for each fixed family, and appropriate logarithmic
averages or subsequences can be selected.

## DDD3. A uniform adversarial bounded-displacement version

For delta>0, define R_*(delta) as the supremum Bayes error over all
measurable tag-dependent observation kernels from (t,X,I) to (t,Y)
supported on |Y-X|_1<=delta. Additional randomness may be sampled.
The deterministic-envelope proof gives, uniformly over all such kernels,

    R_*(delta) <= int E_n(theta)dtheta + min(1,2^n delta)M.

Thus the same dyadic integration proves

    int_0^1 R_*(delta) ddelta/delta <= C_d(C_L+M).           (DDD3.1)

For complete measurability one can use the equivalent same-time
subcoupling formulation: R_*(delta) is the supremum mass of a
subcoupling of nu_0,nu_1 supported on |x-y|_1<=2delta. A common observed
mass lifts to such a subcoupling by disintegration over (t,Y); conversely
send both endpoints of a permitted subcoupling to their midpoint and
send unmatched mass to its original point. Each displacement then has
norm at most delta and the common observed mass is at least the matched
mass. Standard countable compact approximation, or the monotonicity of
this supremum in delta, makes it a measurable scalar function.

In particular R_* is increasing, so (DDD3.1) implies

    R_*(delta)=o(1/log(1/delta)) as delta decreases to zero. (DDD3.2)

This is uniform over the allowed dependent observation kernels for one
fixed prior, but its little-o rate is not structural across all priors.
No assertion is made that a selected-jump receiver, a controlled future
state, or an opposite-tag encounter has a bounded-displacement coupling
with enough common mass. Establishing such an actual-law comparison is
a separate mathematical obligation.
