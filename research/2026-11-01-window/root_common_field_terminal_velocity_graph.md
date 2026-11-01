# A common-field kinetic law can encode terminal velocity in terminal position

Date: 2026-11-01. Author: `/root`; construction independently anticipated
and checked algebraically by `/root/lower_activity`.
Status: complete auxiliary candidate; independent audit requested.
This strengthens STC's one-time singular-position diagnostic. It is not
a positive-time occupation example or a counterexample to the target.

## JFG1. Statement and exact scope

Fix `0<sigma<2` and a physical terminal time `0<T<1`. There is a Borel
common state-field coefficient `a(t,x,v)` with `1/2<=a<=2`, and an
actual real-valued kinetic law with `X'=V` and velocity row

    K(t,x,v,v+w)=c_sigma a(t,x,v)|w|^(-1-sigma),

such that its terminal position is singular and, for a Borel circle-
valued function b,

    exp(i V_T)=b(X_T) almost surely.                    (JFG1)

The row is increment-even, has zero symmetric-truncation drift and no
continuous velocity martingale, and retains fixed stable lower/upper
bounds through the accumulation time T. The law is conservative. On
each velocity strip of width less than `2pi`, (JFG1) is an ordinary
Borel velocity graph; at least one such bounded strip has positive
terminal probability. This assertion concerns precisely one time T.

The coefficient is a deterministic function of the current physical
state and time. It does not retain an extra hidden initial parameter or
use a projection of a different history-dependent coefficient. We do
not infer any classical solution counterexample, raw TGI information
bound, or positive time-integrated carrier from this construction.

## JFG2. Joint focal coordinates and the directional generator

Put `g(t)=T-t` and `Y_t=X_t+g(t)V_t`. Then `dY_t=g(t)dV_t`.
Use the two-dimensional torus for constructing periodic densities in
`(y,v)`, with normalized Haar measure, but construct the actual process
on the real plane. Its positive directional stable operator is

    L_g exp(i(k y+l v))=|g k+l|^sigma exp(i(k y+l v)),
    (k,l) in Z^2.

This is exactly the real stable jump operator along `(g,1)` acting on
periodic functions. For the additive law let `P_{s,t}` have multiplier

    exp[-integral_s^t |g(u)k+l|^sigma du].             (JFG2)

It is a positive, mass-preserving contraction on bounded functions:
it is convolution with the law of the additive stable integral along
these time-dependent directions. Its operators commute in Fourier
space. For a scalar coefficient a the forward density equation is

    partial_t rho=-L_(g(t))(a rho).                  (JFG3)

There is no focal transport defect, because `g'=-1` exactly.

## JFG3. Schedule, old-mode error, and absence of circular choices

Fix `epsilon=1/8` and `delta_n=2^(-n-8)`. Let

    M_0=1,   M_n=product_(j=1)^n(1-epsilon-delta_j)>0.

Choose decreasing positive `h_n`, put `tau_n=T-h_n`, and let stage n
be `[tau_n,tau_(n+1)]`. Require `h_(n+1)<h_n/2`, so `tau_n` increases
to T. Initially choose `h_1<min(T/2,1/2)` and use coefficient one
until `tau_1`. The initial focal torus law is Haar, hence remains so;
write `f_0=1`.

At the start of stage n the density `f=f_(n-1)` is a strictly positive
real trigonometric polynomial of mean one. Its degree bounds are

    D_y=sum_(j<n) k_j,   D_v=n-1,
    ||fhat||_l1<=(1+epsilon)^(n-1),   min f>=M_(n-1). (JFG4)

Choose the schedule so that

    h_n (1+epsilon)^(n-1)(h_n D_y+D_v)^sigma
                                  <=delta_n M_(n-1). (JFG5)

For n=1 this is automatic. For every later n it can be ensured by
making h_n sufficiently small after k_(n-1) has been chosen. For all
`tau_n<=t<=T`, Fourier expansion and `1-exp(-A)<=A` give

    |P_(tau_n,t)f-f|<=delta_n f pointwise.           (JFG6)

Indeed each old mode has total remaining damping at most
`h_n(h_n D_y+D_v)^sigma`. This upper bound is uniform in the eventual
choice of the stage endpoint. The estimates (JFG4) for the NEXT density
follow below uniformly for every `0<h_(n+1)<h_n/2`. Thus choose k_n
first, then h_(n+1) using (JFG5) with the known new degree bounds and
the deterministic lower bound M_n, and finally evaluate f_n at that
endpoint. No density is assumed known before its defining endpoint.

## JFG4. Write one joint Fourier digit while keeping the row positive

Choose a smooth nondecreasing function H on `[0,1]`, equal to zero
near zero and one near one. On stage n put

    H_n(t)=H(4(t-tau_n)/h_n)  on its first h_n/4,
    H_n(t)=1 afterward.

Its derivative is supported where `3h_n/4<=g(t)<=h_n`, and
`|H_n'|<=4||H'||_infinity/h_n`. Define

    phi_n(y,v)=cos(k_n y-v),
    p_t=P_(tau_n,t)f,
    rho_t=p_t+epsilon H_n(t)f phi_n.                 (JFG7)

Choose integer k_n so large that

    k_n>4 sum_(j<n)k_j+4,                            (JFG8)

and the following inverse estimate holds throughout the support of
`H_n'`:

    |L_g^(-1)(f phi_n)|<=2(g k_n)^(-sigma) f.        (JFG9)

Here the inverse is ONLY applied to the finite shifted modes of
`f phi_n` on that time interval. All their eigenvalues are nonzero.
To verify both facts, these modes are `(m+k_n,l-1)` and
`(m-k_n,l+1)` with `|m|<=D_y, |l|<=D_v`. Their eigenvalue arguments
are `+/-g k_n+g m+l-/+1`. The error has magnitude at most
`h_n D_y+D_v+1`, while `g k_n>=3h_n k_n/4`. Taking k_n sufficiently
large gives a relative error less than one half. The mean value theorem
for `|z|^(-sigma)` then bounds the uniform Fourier error in replacing
this inverse by `(g k_n)^(-sigma)f phi_n` by

    C_sigma (g k_n)^(-sigma)
       [(h_n D_y+D_v+1)/(h_n k_n)] ||fhat||_l1.

This is at most `(g k_n)^(-sigma)min f` for sufficiently large k_n,
which proves (JFG9). The spatial frequency of every shifted mode is
nonzero by (JFG8), so `f phi_n` has mean zero as well.

Increase k_n further until

    2 epsilon (4||H'||_infinity/h_n)
                         (3h_n k_n/4)^(-sigma)<=epsilon/4.
                                                               (JFG10)

On the derivative support define

    q_t=p_t-epsilon H_n'(t)L_(g(t))^(-1)(f phi_n),

and set `q_t=p_t` elsewhere. No inverse is taken elsewhere. This
convention is essential: a directional eigenvalue can subsequently
cross zero near T, after the writing ramp has ended, without affecting
the definition or any estimate. The compact derivative support and
the nonzero eigenvalues there make q continuously differentiable in
time and smooth in space on the finite stage. Old Fourier modes may
cross a directional zero, so higher time smoothness is not asserted.

By (JFG6), (JFG9), and (JFG10),

    (1-delta_n-epsilon)f<=rho_t<=(1+delta_n+epsilon)f,
    (1-delta_n-epsilon/4)f<=q_t<=(1+delta_n+epsilon/4)f.

Consequently `a_n(t,y,v)=q_t/rho_t` is positive, C1 in time and smooth in space
on each finite stage, periodic in both variables, and satisfies `1/2<=a_n<=2`.
The exact equation is

    partial_t rho_t=-L_(g(t)) q_t
                  =-L_(g(t))(a_n rho_t).             (JFG11)

After the ramp this remains true with q=p, even though the newly
written oscillation in rho is retained without free diffusion.

At the end of the stage,

    f_n=f_(n-1)(1+epsilon phi_n)+e_n,
    |e_n|<=delta_n f_(n-1).                          (JFG12)

This proves the next lower bound M_n and, by Fourier contraction and
the cosine multiplication budget, the next Wiener bound in (JFG4).
The support degrees are `sum_(j<=n)k_j` and n. The recursive schedule
described above is therefore valid at every stage.

## JFG5. Finite-stage identification with an actual law

Let Z be a standard real symmetric sigma-stable process, normalized
with Levy density `c_sigma|w|^(-1-sigma)`. Start with independent
`Y_0,V_0` uniform on `[0,2pi)`, independent of Z. On every finite stage
solve the real SDE

    dV_t=a_n(t,Y_(t-),V_(t-))^(1/sigma)dZ_t,
    dY_t=g(t)dV_t.                                  (JFG13)

The multiplier and all its spatial derivatives are bounded on that
finite stage, since it is spatially smooth and periodic with a positive
denominator. The usual compensated-small-jump L2 Picard iteration,
interlaced with finitely many driving large jumps, gives its unique
strong stage solution. The state dimension is two but the driving
noise is scalar; no elliptic phase kernel is asserted.

Here is a duality justification of its asserted torus marginals that
does not import a nondegenerate phase regularity theorem. For any
smooth periodic finite-stage terminal test, the backward equation
with generator `-a_n L_g` has a bounded solution that is C1 in time
and smooth in space. Add a small
full Laplacian first and solve by standard Fourier approximation.
Uniform Sobolev estimates follow by differentiating in y and v and
pairing each differentiated equation against that derivative divided
by a_n. The leading dissipation is precisely
`||L_g^(1/2)D^alpha u||_2^2`; the time derivative of the weight has a
finite bound on this finite stage.

For completeness, a differentiated cross term has the form

    <c D^alpha u, L_g D^(alpha-beta)u>,  |beta|>=1,

with a smooth bounded coefficient c. Split L_g into half powers.
The commutator `[L_g^(1/2),c]` is L2 bounded uniformly for bounded g:
its one-dimensional jump integral contains the factor
`c(z+w(g,1))-c(z)`, bounded by `C min(|w|,1)`, integrable against
`|w|^(-1-sigma/2)dw` because `sigma/2<1`. Meanwhile

    ||L_g^(1/2)D^(alpha-beta)u||_2<=C||u||_(H^m)

for `|alpha|<=m`, since the directional half-order is less than one.
Young's inequality absorbs an arbitrary small multiple of the leading
directional dissipation and bounds the remainder by `C_m||u||_(H^m)^2`.
The viscosity contribution is handled by integration by parts with
the positive weight; its constants are uniform as viscosity decreases.
Gronwall thus gives every fixed H^m norm. Compactness, with time
derivatives controlled two Sobolev orders lower, removes viscosity.
Sobolev embedding at arbitrarily large m supplies the smooth bounded
test needed for Ito's formula. This argument does not claim control
of all phase derivatives by directional dissipation.

Ito and backward duality give uniqueness of finite-measure forward
solutions on a finite stage. The explicit positive smooth rho in
(JFG11) is therefore exactly the actual torus law. Induction identifies
every stage endpoint f_n. The initial additive wait preserves Haar.

## JFG6. Real process through T and the common state field

The stage solutions concatenate on `[0,T)`. Their stable multiplier
is bounded above and below by fixed positive constants. Its stochastic
integral has a finite cadlag extension through T: the compensated
driving small-jump part has bounded L2 bracket, and the driving large-
jump part has only finitely many jumps on a compact time interval.
There is no jump at the deterministic time T. The same assertion holds
for Y, whose multiplier is g times this bounded multiplier.

Set `X_t=Y_t-g(t)V_t`. Stochastic integration by parts gives `dX_t=V_t dt`.
It holds through T by continuity and boundedness of cadlag V, and

    X_T=Y_T.                                         (JFG14)

The physical coefficient is the ONE deterministic Borel field

    a(t,x,v)=a_n(t,x+(T-t)v,v)  on stage n,

with coefficient one before the first stage and after T; choose any
allowed value at stage boundary times. Changing driving marks by the
positive scalar multiplier gives exactly the row in JFG1. Symmetry
cancels the drift change between driving and physical truncations.
Thus no lower bound or actual-law identity is lost at the infinite
stage accumulation. Subsequent extension with coefficient one is
ordinary stable kinetic evolution.

## JFG7. A joint Riesz limit and exact terminal decoding

Put

    Q_n(y,v)=product_(j=1)^n[1+epsilon cos(k_j y-v)].

Each Q_n is a probability density on the two-torus: for every fixed v
its integral in y is one by the strong spatial frequency separation.
Every fixed joint Fourier coefficient stabilizes, because sufficiently
late factors introduce a spatial frequency larger than all preceding
frequencies combined. Hence `Q_n dy dv` converges weakly to a unique
probability `mu_R`. Multiplying the relative comparisons (JFG12) gives

    c_* Q_n<=f_n<=C_* Q_n,                            (JFG15)

with positive finite constants independent of n. Actual path continuity
at T and the finite-stage marginal identification imply that the joint
terminal torus law mu satisfies

    c_* mu_R<=mu<=C_* mu_R.                           (JFG16)

Here all torus integrals use normalized Haar measure.

To identify the support, define

    A_N(y)=N^(-1)sum_(j=1)^N exp(i k_j y).

The finite product identities, followed by weak convergence, give

    integral |A_N(y)-(epsilon/2)exp(i v)|^2 dmu_R
                                  =(1-epsilon^2/4)/N. (JFG17)

Indeed at each fixed v, each digit has mean `(epsilon/2)exp(i v)`
and distinct digits have zero centered covariance. Frequency
separation makes their required Fourier representations unique.
Under Haar measure in y, `integral|A_N|^2=1/N`. Chebyshev and
Borel--Cantelli along `N=2^m` therefore give

    A_(2^m)(y)->0                         for Haar-a.e. y,
    A_(2^m)(y)->(epsilon/2)exp(i v)        for mu_R-a.e. (y,v).

The same second limit holds mu-almost everywhere by (JFG16). Let N be
the Borel set where the first sequence has a limit of modulus epsilon/2.
It is Haar-null and carries the terminal spatial torus marginal. On N
define b(y) to be twice that limit divided by epsilon, and extend b
arbitrarily as a circle-valued Borel map elsewhere. Then

    exp(i V_T)=b(Y_T)=b(X_T) almost surely.

Periodic lifting of N is a real-line Lebesgue-null set carrying X_T.
On any velocity interval of length less than `2pi`, the exponential is
injective; its Borel inverse gives an ordinary terminal graph there.
A countable bounded cover of the real velocity line ensures that at
least one such graph restriction has positive terminal probability.

## JFG8. What this tests and what remains untouched

The construction shows that an actual common-field law with uniform
stable lower activity can have both singular position and a velocity
graph at a selected terminal time. Therefore neither fixed-time
spatial density nor fixed-time exclusion of all Borel velocity graphs
can serve as a general shortcut. The lower-floor projection estimates
remain compatible: the terminal support is non-atomic and can have
positive dimension.

This does not contradict the chronological whole-graph exclusions,
which assume an identity for dt dP-almost every point on an interval,
or the smooth-hypersurface zero-occupation theorem. A singleton time
has zero occupation measure. Nor does it give the occupation-weighted
TGI experiment: its source time varies over a set of positive measure,
whereas this construction arranges one fixed focal time T. Repeating
countably many focal blocks still singles out only a dt-null time set.
The original Holder target and the arbitrary positive-time carrier
obligation remain open.

The starting point is STC, `lower_activity_stable_singular_terminal_construction.md`.
The new ingredients are the joint focal directional operator, a ramp
supported away from its changing spectral zeros, an explicit recursive
schedule, and joint Riesz decoding of the terminal velocity.
