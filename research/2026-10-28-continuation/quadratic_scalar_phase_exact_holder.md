# Exact Holder estimate for a quadratic moving phase, sigma at least one

Date: 2026-10-28. Author: `/root/coupling`.
Status: proper-class candidate, independent audit requested.
Dependencies: audited original-classical/label reduction and ASC/ACH
interfaces; new bounded-drift Fourier extension BDF.

## QPH1. One-dimensional statement

Retain the complete target in `../../launch_message.txt`. Set d=1,
sigma=2s in [1,2), and impose the extra coefficient form

    K(t,x,v,v+w)=kappa(x+a t+(q/2)t^2,w),
    a in R,       |q|<=B<infinity.                       (QPH1.1)

The coefficient is independent of current velocity v. It is otherwise
arbitrary Borel in its displayed arguments, increment-even, and has
the original stable bounds. Then the target's interior Holder estimate
holds with some positive exponent and constant depending only on
s,lambda,Lambda,B. In particular the constants are independent of a
and of the measurable function kappa. This is a qualitative candidate;
no numerical exponent is given. The unrestricted target is not claimed.

## QPH2. Exact invariance and the raw Markov diagonal

Time translation replaces a by a+q t0 and leaves q unchanged. Space
translation adds a constant to kappa's first argument. A Galilean
shift and kinetic dilation t=t0+r^sigma t',
x=x0+r^sigma v0 t'+r^(1+sigma)x' give, after absorbing constants and
the positive scalar factor into kappa,

    x'+a_r t'+(q_r/2)t'^2,
    a_r=(a+q t0+v0)/r,
    q_r=q r^(sigma-1).                                 (QPH2.1)

Thus shrinking scales r<=1 preserve |q_r|<=B precisely in the stated
sigma>=1 range. Time reversal or the reflection used to put the actual
transport in the convention X'=V can change the signs of a,q, but
preserves their allowed ranges. Current-velocity independence is also
preserved.

Use the original-classical sharp-failure sequences and the marked
fixed-channel ROR construction as in XIH/ACH/ASC. Extend kappa in its
one phase argument, retaining independence of current velocity. Make
the small-increment baseline replacement and remove the same fixed
finite channel J(w). Both operations preserve (QPH1.1). Finite-stage
phase absolute continuity pays the original equation/source null sets;
there is no coefficient repair depending on arbitrary (t,x,v) bases.

The raw residual diagonal Q_n converges to the same actual LSP law Q
with nontrivial spatial tag I=chi(t,X_t). Its original Markov laws have
coefficients

    kappa_n(X+a_n t+(q_n/2)t^2,w),       |q_n|<=B.

Only the raw laws retain this form and a Markov property. Pass to a
subsequence with q_n->q and either a_n->a in R or |a_n|->infinity.
All statements about Q below use only its actual stable characteristics,
its path limit, and the exact label. The original limiting V has zero
drift, as required by LSP; accelerated variables are introduced only
after that construction.

## QPH3. The exact accelerated variables

For each raw law put

    Xhat_t=X_t+(q_n/2)t^2,
    U_t=V_t+q_n t,
    Y_t=Xhat_t+a_n t.

Then Xhat'=U, Y'=a_n+U, U has constant velocity drift q_n, and its jump
density is kappa_n(Y,w). Hence (Y,U) is an autonomous strong Markov
family. The coefficient has no hidden physical-time variable after
this change. This is exactly where independence of the accelerated
velocity is needed: a general kappa(Y,V,w) would become
kappa(Y,U-q_n t,w) and would not give the required common continuation.

Work after a deterministic interior time t0, as in ACH3. Reset elapsed
time to zero, absorb a_n+q_n t0 into a_n, and absorb the constant phase
offset into kappa_n. The same formulas then hold with U_0=V_(t0).
Choose a common boundary-zero phase box for both tags using actual
full phase support. Raw restricted sublaws converge to the corresponding
positive restricted sublaws of Q.

## QPH4. Bounded a: smooth killed physical arrival times

If a_n->a, choose the common initial velocity near 1-a. Put

    W_n=U_n+a_n,       W=V+qt+a.

Choose positive slab endpoints m,M with fixed margins, and kill at
exit from m<W_n<M. Since Y'=W_n, the clock y=Y has velocity generator

    (q_n/W) partial_W + [kappa_n(y,w)/W] jump operator,

and the physical arrival clock has derivative 1/W. The drift is bounded
by B/m and the stable constants by lambda/(2M),Lambda/m after LSP's
channel removal. This is a genuine Markov velocity family in y.
PVC together with BDF gives a uniform smooth-density Fourier bound
for its killed arrival-time law at any fixed positive elapsed y length.

The ACH4 killed-law passage applies verbatim with W_n=V_n+q_n t+a_n
in place of V_n+c_n: these paths converge in J1, and
Y_n=X_n+a_n t+(q_n/2)t^2 converges uniformly on compact intervals.
The unrestricted first hit of a plane is independent of the chosen
slab endpoints. Generic endpoints exclude atoms of its prefix extrema;
jump planes are excluded by pathwise countability. Compactness of
retained arrival times rules out false survival in the approximants.
Choose the plane interval and terminal-time buffer as in ACH4 so that
all alive arrivals occur before the available physical horizon. This
introduces no physical-time truncation into the Fourier measure.

Thus the exact killed arrival laws of Q have smooth densities for
almost every selected plane. Pathwise change of variables dY=W dt
transfers the immutable label to

    I=chi(t0+tau_y, y-a tau_y-(q/2)tau_y^2)             (QPH4.1)

at almost every retained plane. Their densities are segregated.

Both have full support on a common open arrival-time interval. Prescribe
a clock-speed path W inside (m,M), starting near one, with the desired
integral. The corresponding original velocity center is
V=W-a-qt, a Lipschitz path with controlled slope depending on B and
the chosen transition. The actual stable tube construction pays its
positive probability under each initial tagged sublaw, while W remains
strictly inside the slab. This is valid under the non-Markov limiting
law. Smooth density, common open support and segregation contradict
each other exactly as in ACH5.

## QPH5. Divergent a: smooth confined accelerated positions

Suppose |a_n|->infinity. Choose the initial common box near (0,0) and
kill when |U_n|=|V_n+q_n t| leaves a fixed interval (-R,R), with R
chosen generically from an interval with ample margins. On this region
the clock

    z=t+Xhat_t/a_n

is increasing for |a_n|>=2R. Its additive variable A_z=-Xhat_(tau_z)
has transport f_(a_n)(U)=-a_n U/(a_n+U), and its velocity generator has

    drift q_n a_n/(a_n+U),
    jump density [a_n/(a_n+U)] kappa_n(a_n z,w).       (QPH5.1)

The drift is bounded by 2B, the stable factor lies in [2/3,2], and all
transport derivative bounds are the uniform NMC3 ones. BDF therefore
gives uniform smooth-density Fourier estimates for the killed A laws.

The inverse-clock comparison applies to Xhat, whose derivative U is
bounded by R before killing. Hence tau_z-z=O(1/|a_n|) on retained
paths. Choose R so that the limiting prefix supremum
sup_(r<=t)|V_r+qr| has no atom at R for almost every relevant t.
The direct confined-marginal identification in ACH6 then applies,
since U_n converges in J1 to U=V+qt and Xhat_n converges uniformly to
Xhat=X+(q/2)t^2. Thus the limiting actual confined Xhat marginals have
smooth spatial densities. Deterministic translation by -(q/2)t^2
gives smooth densities for the corresponding confined X marginals.

These inherit the exact spatial label. They have full support on a
common open position interval: prescribe any appropriate near-constant
U inside (-R,R), and use the original velocity center V=U-qt. Actual
stable tubes pay the positive probability while retaining the strict
U constraint. The same common-support/continuity contradiction excludes
this alternative for both signs of a_n.

## QPH6. Conclusion and critical limitations

Both subsequences are impossible. The audited STF/STE bridge therefore
returns the exact target's Holder estimate under QPH1. The bound B is
an explicit extra parameter. The proof is uniform in a because it treats
every finite limit and every divergent subsequence of a_n.

The sigma>=1 restriction is essential to the proof as written: natural
Fourier scaling keeps bounded velocity drift bounded, and the curvature
parameter q_r in (QPH2.1) stays within B. For sigma<1 neither is uniform.
No all-sigma quadratic-phase theorem is asserted. Likewise arbitrary
dependence on current velocity cannot be included without paying the
hidden physical time in QPH3.

## QPH7. Vector extension with the same paid mechanism

The same candidate proof in any dimension d uses the more precise form

    K(t,x,v,v+w)=kappa(x1+a t+(q/2)t^2,v_perp,w),
    |q|<=B,       1<=sigma<2.                           (QPH7.1)

Dependence on v_perp is allowed; dependence on v1 is excluded. Set
Xhat=X+(q/2)t^2 e1 and U=V+qt e1. Then v_perp=U_perp, so the raw
autonomous Markov pair (Y,U), Y=Xhat1+a t, has jump density
kappa(Y,U_perp,w) and drift q e1.
In the original-classical realization extend the coefficient only in
its phase and transverse-velocity arguments; do not introduce a cutoff
depending on v1. The stopped equation region and phase-density payment
of source-null sets are unchanged.

For bounded a use the vector arrival variable (physical time,X_perp)
and transport (1/(a+U1),U_perp/(a+U1)). The clock drift is
q e1/(a+U1). On a retained velocity ball away from a+U1=0, VCF+BDF
gives smooth vector arrival laws. ASC3--5's ball-radius selection,
compact-arrival passage, label change of variables and common open
arrival support apply with the extra deterministic quadratic term in
the first position coordinate. The target velocity for the support
construction is chosen using the same explicit local inverse of the
transport map; its original center is U-qt e1.

For divergent a use VCF3's vector transport
(-a U1/(a+U1),a U_perp/(a+U1)) and clock drift
q e1 a/(a+U1), bounded by 2B. The vector arrival variable converges to
the full accelerated position, up to reflection of the first coordinate.
Generic-radius confinement, smooth-density passage and common reachable
open position support are exactly ASC6 with U in place of V. Translation
back to X preserves both smoothness and segregation.

Under a Galilean translation the transverse velocity is merely shifted,
which can be absorbed into kappa. Dilation preserves independence of
v1 and changes q as in (QPH2.1); rotations allow any fixed unit spatial
direction in place of e1. Hence the same compactness contradiction
gives structural constants depending on d,s,lambda,Lambda,B for
(QPH7.1). This vector extension is part of the present audit request,
not a claim about arbitrary nonlinear phases or arbitrary x-dependence.
