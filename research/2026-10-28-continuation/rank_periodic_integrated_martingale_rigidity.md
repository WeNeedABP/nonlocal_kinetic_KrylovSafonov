# Translating-periodic integrated martingales: no spatial moment is needed

Date: 2026-10-28. Author: `/root`.
Status: complete auxiliary strengthening; independent audit requested.
This strengthens TPM without changing its frozen source or earlier audit.
It does not exclude arbitrary nonperiodic stable kinetic laws.

## PIM1. Statement

Let X be adapted and continuous, V a cadlag TRUE integrable martingale
on a finite interval [a,b], and X_t-X_s=integral_s^t V_r dr. Assume only
that X_a is finite almost surely; no spatial moment is required.
Suppose L>0, b-a>L, and c is a deterministic constant such that

    Law(X_(t+L))=Law(X_t+cL),       a<=t<=b-L.

Then V_t=c for dt times probability almost every point, and

    X_t=X_a+c(t-a),               every t in [a,b], almost surely.

The terminal value V_b can have a martingale jump without affecting
this position conclusion. Right continuity also gives V_t=c for all
t<b outside one path-null set. The proof works componentwise in any
dimension, with vector c. We give the scalar proof.

## PIM2. A finite relative convex potential

Put Y_t=X_t-ct and U_t=V_t-c. The family of stopped values U_tau,
tau<=b, is uniformly integrable, since U_t=E[U_b|F_t]. Moreover

    E integral_a^b |U_r|dr <=(b-a)E|U_b|<infinity.

Take phi(y)=sqrt(1+y^2), so |phi'|<=1 and phi''>0 everywhere. Define

    g(t)=E[phi(Y_t)-phi(Y_a)].

This is a well-defined FINITE expectation of a difference, even when
both separate expectations of phi are infinite. Indeed its absolute
value inside the expectation is at most integral_a^t |U_r|dr.
Pathwise differentiation and Fubini give

    g(t)-g(s)=integral_s^t E[phi'(Y_r)U_r]dr.        (PIM2.1)

Translation periodicity says Y_(t+L) and Y_t have the same law.
Their phi-difference is integrable. Apply equality of expectations
first to the bounded function min(phi,N). Its difference is bounded
by |phi(Y_(t+L))-phi(Y_t)|, so dominated convergence gives

    E[phi(Y_(t+L))-phi(Y_t)]=0.

Consequently g(t+L)=g(t) on its full overlap interval. No subtraction
of two infinite quantities occurred.

## PIM3. Convexity and strict rigidity

The cadlag process F_t=phi'(Y_t)U_t has, by integration by parts,

    F_t=F_a+M_t+A_t,
    M_t=integral_a^t phi'(Y_r)dU_r,
    A_t=integral_a^t phi''(Y_r)U_r^2 dr.             (PIM3.1)

Y is continuous and of finite variation on each sample path. Thus
there is no jump or quadratic-covariation correction from phi'(Y).
A is continuous, adapted, increasing, and pathwise finite; the latter
uses boundedness of a cadlag U on a compact interval. M is initially
only a local martingale, which is sufficient.

Crucially F is of class D because |F_tau|<=|U_tau| for every stopping
time. Localize M so its stopped expectations vanish. The corresponding
F stopped values are uniformly integrable and converge to F_t. Since
the stopped A values increase to A_t, monotone convergence in

    E A_(t wedge tau_n)=E F_(t wedge tau_n)-E F_a

proves E A_t<infinity and E F_t=E F_a+E A_t. The same argument with
past events gives the true submartingale property; alternatively this
is the usual class-D local-submartingale argument. In particular E F_t
is nondecreasing. Equation (PIM2.1) makes g convex.

A convex function with g(t+L)=g(t) throughout an interval of overlap
of positive length is constant on [a,b]. For completeness, at almost
every t in (a,b-L), both derivatives exist and g'(t+L)=g'(t).
Monotonicity of the derivative forces g to be affine between these
two points; their equal values force slope zero. Such intervals, with
t chosen from a full-measure set, cover (a,b). This uses b-a>L, not
two complete periods.

Therefore E F_t is constant on the interior, and E A_t is constant
there. Its value is zero by letting t decrease to a, using the
integrable increasing A_b. Thus A_b=0 almost surely. Since phi'' is
strictly positive, U=0 for dt times probability almost every point.
Fubini and the integral equation for X prove PIM1. Right continuity
gives its optional strengthened statement before b.

## PIM4. Consequence and limits for the retained diagnostics

The exact period-one translations of the two HTC/HBP/HFS/HLG marginal
families force velocities +1 and -1 under any hypothetical TRUE
integrable-martingale representations. Their segregated ordinary
occupation densities and full support (or HTC's compact support order)
then contradict the positive overlap of the two rigid translating
densities, by the same change of variables as TPM3--4.

Hence BOTH fixed marginal families cannot acquire such representations,
even when the chosen rank profile has infinite first and second spatial
moments. This includes the original Cauchy full-support profile. The
obstruction belongs to the marginal evolution, not just to the displayed
deterministic quantile paths.

True integrable martingality remains essential. A full stable velocity
of order sigma<=1 need not have it. No claim is made for merely local
martingales, for arbitrary nonperiodic marginals, or for changes of law
that alter the displayed translation identities. The authoritative
Holder target remains unresolved.
