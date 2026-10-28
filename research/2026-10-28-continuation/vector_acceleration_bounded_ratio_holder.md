# Vector acceleration with controlled transverse size

Date: 2026-10-28. Author: /root/general_closure.
Status: complete proper-class candidate; independent audit requested.
Dependencies: QPU, QLP, DMT, and the same original-classical LSP bridge.
The unrestricted target remains open.

## VAP1. Statement and the all-order shear corollary

Write sigma=2s. For a real a and a vector q=(q_1,q_perp), consider

    K(t,x,v,v+w)=kappa(x_1+a t+(q_1/2)t^2, v+qt, w).       (VAP1.1)

The displayed kappa is arbitrary measurable, increment-even, and satisfies
the original stable bounds. There is no extra physical-time or transverse
position argument. All other hypotheses and the classical solution scope
are exactly those of ../../launch_message.txt.

If 1<=sigma<2 and, for a fixed B<infinity,

    |q_perp|<=B(1+|a|+|q_1|),                            (VAP1.2)

then the exact target Holder estimate holds with alpha,C depending only
on d,s,lambda,Lambda,B. In particular this includes bounded transverse
acceleration, with no bound on the affine slope or longitudinal
acceleration. The proof below allows the larger cone (VAP1.2).

There is also a simpler corollary at EVERY order 0<sigma<2: if

    |q_perp|<=B|q_1|,                                    (VAP1.3)

apply the simultaneous linear position/velocity change

    T(x_1,x_perp)=(x_1,x_perp-(q_perp/q_1)x_1).

It preserves transport, leaves the first coordinate unchanged, and maps
q to q_1 e_1. The transformed increment kernel is

    K_tilde(z)=K(T^-1 z)|det T^-1|.

Here det T=1 and both T,T^-1 have norms bounded in terms of B, so the
stable bounds and increment evenness are preserved with constants
depending only on the original constants and B. QPU applies. Its local
estimate applies on standard kinetic cylinders contained in the
transformed ellipsoidal equation region. The original target interior
has a uniform transformed boundary margin depending only on B; choose
one smaller cylinder radius accordingly, use QPU after the usual
translation/dilation, and compare Euclidean distances through T. A finite
cover and the L-infinity estimate for separated pairs give the original
interior norm. If q_1=0, (VAP1.3) implies q=0 and T=identity.

The remaining proof concerns (VAP1.2), without a lower bound on |q_1|.

## VAP2. The exact class under the sharp-failure reduction

The class-preserving extension and original raw marked-channel realization
are exactly QPU2 with U=v+qt in every velocity component. Extend kappa
in (Y,U), preserve evenness and the stable interval there, and perform
the small-jump replacement and the finite-channel split before passing
to the original-classical marked diagonal. No new weak-solution class
or post-limit splitting is introduced.

At a kinetic translation/dilation by r<=1 about a bounded original
interior point (t_0,x_0,v_0), the parameters become

    a_r=(a+q_1 t_0+v_(0,1))/r,
    q_r=q r^(sigma-1).                                  (VAP2.1)

Constant shifts and positive dilations in (Y,U) are absorbed into kappa.
For |t_0|,|v_(0,1)|<=1, (VAP1.2) gives

    |q_perp,r|
      <=B[2r^(sigma-1)+r^sigma |a_r|+2|q_(1),r|]
      <=2B(1+|a_r|+|q_(1),r|),                           (VAP2.2)

where the final inequality uses sigma>=1. The harmless fixed bounds on
the original interior change only the numerical factor. Reflection and
bounded restart translations preserve this bounded-plus-relative form.
One can use the total translation/dilation from the original cylinder,
so there is no accumulation of constants through iterated notation.

Thus a failed estimate would produce the SAME actual LSP law Q as in
QPU, through raw laws whose parameters satisfy (VAP1.2) with one fixed
enlargement of B. The two positive tags have I=chi(t,X_t) for dt times
Q-almost every point, and Q retains the original actual stable
characteristics and zero symmetric-truncation drift.

For each raw law the state

    Y=X_1+a t+(q_1/2)t^2,
    W=V_1+a+q_1t,
    Z=V_perp+q_perp t

is literally autonomous strong Markov: Y'=W, (W,Z) has deterministic
drift (q_1,q_perp), and its jump kernel is kappa(Y,W-a,Z,w).
This is supplied by the original additive-baseline/finite-interlacing
construction. All clock and coordinate changes below use this actual
raw family, not generator closure or a Markov property of Q.

## VAP3. Bounded parameters

If |a_n|+|q_(1),n| stays bounded, (VAP1.2) bounds q_perp,n too. Pass
to convergent parameters and restart as in QPU3 in one common phase box
with positive W. Work on a small common clock interval y=Y. Choose
the same global increasing h, equal to W^2/2 on the retained interval,
and put

    E_1=h(W)-q_1 y,
    R_n(y,e)=integral_(y_*)^y q_perp,n /
                         h^-1(e+q_(1),n z) dz,
    E_perp=Z-R_n(y,E_1).                                 (VAP3.1)

The formula for R is needed only on a compact retained (y,e) region.
Extend its integrand smoothly in e outside a slightly larger region,
with uniformly bounded first two derivatives. This makes the complete
velocity map a global smooth triangular diffeomorphism with uniform
biLipschitz and Hessian bounds along the convergent subsequence.

In y-time the original deterministic velocity drift is
(q_1/W,q_perp/W). The ordinary drift of E_1 vanishes, and
partial_y R=q_perp/W cancels the ordinary transverse drift. DMT therefore
pays the ACTUAL transformed truncation drift at all stable orders; no
symmetry is falsely imposed on the transformed kernel.

Use the additive arrival vector

    A=(physical elapsed time,
       X_perp+(q_perp/2)(physical elapsed time)^2).

After absorbing the restart constants, its transport is

    G_n(y,E)=(1/W, [E_perp+R_n(y,E_1)]/W),
    W=h^-1(E_1+q_1 y).

Its derivative determinant is -W^(-(d+2)) on the retained region;
the extra first-column terms do not change this triangular determinant.
The required derivative bounds and time modulus are uniform. DMT4
gives uniform killed Fourier-TV bounds on a fixed E-ball. The specific
killed-Q identification is QPU4 applied to (VAP3.1): parameter
convergence gives J1 convergence of the physical E path, the positive
clock gives the physical buffer, and a generic radius excludes the
prefix-maximum boundary for almost every terminal plane.

At a fixed y, the arrival vector determines physical phase by

    t=A_1,
    X_1=y-at-(q_1/2)t^2,
    X_perp=A_perp-(q_perp/2)t^2.

It therefore retains the binary tag. Actual velocity tubes and the
invertible derivative of G give both tagged measures full support on
one common open arrival ball, as in QPU4. Their smooth densities cannot
be segregated. This disposes of every bounded parameter subsequence.

## VAP4. Large longitudinal parameters and exact transverse correction

Otherwise set

    L_n=|a_n|+|q_(1),n| -> infinity,
    c_n=a_n/L_n -> c,
    d_n=q_(1),n/L_n -> d,
    delta_n=q_perp,n/L_n -> delta.

By (VAP1.2), delta_n is bounded, and |c|+|d|=1. Select a compact
physical interval on which b(t)=c+dt has a fixed sign epsilon and is
bounded away from zero. Use all the longitudinal definitions of QLP:

    phi_n(t)=c_n t+(d_n/2)t^2,
    theta=Y/L_n,
    y=epsilon theta,
    s=W/L_n,
    E_1=L_n h(s)-L_n c_n^2/2-d_n Y,
    A_n=c_n^2+2d_n theta,
    B_n=A_n+2E_1/L_n,
    T_n=the local inverse of phi_n,
    G_(1),n(y,e)=L_n[(A_n+2e/L_n)^(-1/2)-A_n^(-1/2)].

As in QLP, h is a global increasing or decreasing diffeomorphism
matching s^2/2 on the selected signed interval. Thus |s|=sqrt(B_n)
and dy/dt=|s| on the alive region; no false receiver branch is admitted.

Choose a fixed primitive H_n with

    partial_y H_n(y,e)=G_(1),n(y,e),
    H_n(y_*,e)=0.                                       (VAP4.1)

Extend the integrand smoothly in e outside the retained interval before
integrating. H_n and its first two e derivatives and first time
derivatives are uniformly bounded; they converge on the retained
region along the parameter subsequence. Set

    E_perp=Z-q_perp,n T_n(theta)-delta_n H_n(y,E_1).       (VAP4.2)

The ordinary y-drift of E_1 vanishes. The ordinary y-drift of
Z-q_perp,n T_n(theta) is

    q_perp,n[1/sqrt(B_n)-1/sqrt(A_n)]
       =delta_n G_(1),n(y,E_1),

which is canceled EXACTLY by (VAP4.1). As a map of (W,Z) the complete
transformation is triangular, globally biLipschitz with uniformly
bounded Hessian. The longitudinal curvature is O(1/L_n); the
transverse curvature need only be O(1), since delta_n is bounded.
DMT consequently gives the uniform local maximal bound at every order.
Its drift remains the precise transformed symmetric-cutoff integral.

At fixed (y,E), W is recovered from the global h inverse, and

    Z=E_perp+q_perp,n T_n(theta)+delta_n H_n(y,E_1).

Thus the entire original rough receiver kernel is determined by
(y,E). The literal autonomous strong-Markov clock and the invertible
velocity change give the required raw Markov continuation.

Take the renormalized additive arrival vector

    U_1=L_n[t-T_n(theta)],
    U_perp=X_perp+(q_perp,n/2)[t^2-T_n(theta)^2].          (VAP4.3)

Its exact clock transport is

    U_1'=G_(1),n(y,E_1),
    U_perp'=[E_perp+delta_n H_n(y,E_1)]/sqrt(B_n)
                     +delta_n T_n(theta)G_(1),n(y,E_1). (VAP4.4)

This follows by differentiating (VAP4.3) before substituting (VAP4.2),
so no arrival-time-dependent coefficient is left in the transport.
The derivative matrix is lower triangular by blocks, with

    det D_E G_n=-B_n^(-(d+2)/2).

All required derivative bounds and the clock-time modulus are uniform.
DMT4 gives the same uniform killed Fourier-TV estimate as QLP.

## VAP5. Confinement, specific killed limit, and the tag contradiction

Kill in one fixed E-ball. On that ball G_1 and hence U_1 are uniformly
bounded, starting from the bounded known-time phase box. Put
s_0=b_n(T_n(theta)). The exact longitudinal identities of QLP are

    t=T_n(theta)+U_1/L_n,
    X_1=-s_0 U_1-d_n U_1^2/(2L_n),
    V_1=2E_1/(s+s_0)-d_n U_1.

The exact transverse identities are

    V_perp=E_perp+delta_n H_n(y,E_1)-delta_n U_1,
    X_perp=U_perp-delta_n T_n(theta)U_1
                         -delta_n U_1^2/(2L_n).         (VAP5.1)

The bounded transport (VAP4.4) bounds U_perp. These identities bound
all physical positions and velocities and force arrivals O(1/L_n)
from the deterministic time T_n(theta). Thus there are no remote
arrivals hidden by the energy killing.

The limiting physical energy and arrival at time t are

    E_1=b(t)V_1-dX_1,
    E_perp=V_perp-delta X_1/b(t)
                  -delta H(epsilon phi(t),E_1),
    U_1=-X_1/b(t),
    U_perp=X_perp-delta t X_1/b(t).                      (VAP5.2)

Parameter convergence and the actual raw convergence give J1
convergence of the energy paths on the compact physical interval.
The generic fixed-radius/prefix-maximum argument of QLP4 identifies
the Fourier limit with the SPECIFIC killed marginal of Q for almost
every clock plane. Actual deterministic-time velocity jumps have zero
probability, and (VAP5.1) gives the compact arrival buffer. Variable
initial clock values differ from their deterministic values by O(1/L_n)
and are handled by the same uniformly positive elapsed-clock mixture
argument as QLP. No Markov law is asserted for Q.

At each limiting plane the physical time is deterministic. The map
from X to U in (VAP5.2) is an invertible linear map: recover
X_1=-b(t)U_1 and X_perp=U_perp-delta t U_1. Thus the LSP spatial tag
still separates the two limiting smooth arrival densities.

Both tagged branches have full support on a common open U-ball by the
actual velocity-tube argument used in QLP5 and QPU4. One useful direct
check is that along a constant-original-velocity path E_1 is constant
and

    d(X_1/b)/dt=E_1/b^2,
    d[H(epsilon phi(t),E_1)]/dt=-E_1/b^2.

Hence the limiting E_perp in (VAP5.2) is constant too. These base paths
have a strict fixed-energy margin; small smooth original-velocity
perturbations vary the arrival vector over an open ball because the
transport derivative above is invertible. The actual stable tube
lemma supplies positive probability for both initial tagged mixtures.
Their continuous nonnegative densities cannot have disjoint supports
while each has full support on that same open ball. This contradicts
LSP and completes the candidate proof of (VAP1.2).

## VAP6. Precisely unpaid sector and the subcritical obstruction

For unrestricted vector parameters, normalize instead by
N=|a|+|q|. The longitudinal clock can degenerate identically when

    a/N -> 0, q_1/N -> 0,
    |q_perp|/N -> 1.                                   (VAP6.1)

This transverse-dominant sector is excluded by (VAP1.2). Equivalently,
with L=|a|+|q_1|, it corresponds to unbounded |q_perp|/(1+L).
The preceding uniform coordinate/transport bounds do not cover it.

For sigma<1 even a fixed finite transverse acceleration with q_1=0
can enter that sector after blowup: choose a+v_(0,1)=0, so a_r=0,
while q_perp,r=q_perp r^(sigma-1) diverges. Therefore (VAP1.2), or
the weaker condition without its constant 1, cannot be declared a
subcritical Holder theorem by this argument. The all-order exact-ratio
corollary (VAP1.3) remains valid. No unrestricted theorem or
counterexample is asserted here.
