# Exact Holder estimate for accelerated autonomous kernels, uniformly in the parameters

Date: 2026-10-28. Author: /root/general_closure, with the large-parameter
and transformed-drift arguments independently reconstructed by /root,
/root/conditional_rank, /root/lph_audit and /root/minty_boundary.
Status: complete proper-class candidate; standalone audit requested.
The unrestricted target remains open.

## QPU1. The precise theorem

Retain every hypothesis, convention and conclusion of the authoritative
problem in ../../launch_message.txt. Write sigma=2s in (0,2). In addition
assume, in one fixed orthonormal coordinate system,

    K(t,x,v,v+w)
      =kappa(x_1+a t+(q/2)t^2, v+q t e_1, w),
    a,q in R.                                          (QPU1.1)

The function kappa is arbitrary measurable in its displayed arguments,
increment-even in w, and obeys the original stable bounds. There is
no separate dependence on physical time or transverse position. All
components of the displayed accelerated velocity are allowed; an
additional independent original-v_1 argument is not included. The
historical QPH class kappa(phase,v_perp,w) is a special case.

Then there exist alpha in (0,1) and C<infinity depending ONLY on
d,s,lambda,Lambda such that every bounded classical solution in the
authoritative target satisfies

    ||f||_(C^alpha((1/2,1) x B_(1/2) x B_(1/2)))
       <=C (||f||_(L^infinity(D))+||h||_(L^infinity(Q))). (QPU1.2)

The constants are uniform over all real a,q, with no curvature bound
and no dependence on kappa's measurable oscillation. Rotation allows
any fixed unit spatial direction in place of the first coordinate.
This is a qualitative Holder estimate; no numerical exponent is supplied.

## QPU2. Class-preserving classical reduction and the actual raw family

The original-classical sharp-failure reduction is the already audited
STF/STE/DSC/LSP bridge used in XIH and ASC. The exact extra-class
interface is QPH2/QPH7 in quadratic_scalar_phase_exact_holder.md and
ASC's full velocity dependence. Here extend kappa only in its phase
and ACCELERATED velocity arguments, then make the small-increment
additive-baseline replacement and split off the fixed finite even
channel J(w) BEFORE any marked-channel limit. The extension is directly
available: extend the represented measurable kappa on its argument
space, clip it to the stable interval and enforce increment evenness
there, leaving its values on the original equation region unchanged.
It introduces no separate physical-time argument. The raw phase-density
argument pays original equation/source null sets exactly as in QPH.

The fixed channel is retained as an actual separate Poisson count;
the no-channel sublaw passes through the marked raw diagonal exactly
as in XIH/ASC and ROR. The residual lower stable bound remains a fixed
positive fraction of lambda. This is the designated original-classical
sequence, not a freely substituted weak solution or a later splitting
of a limiting law.

The coefficient class is closed under all transformations in that
reduction. A kinetic translation/dilation gives

    a_r=(a+q t_0+v_(0,1))/r,
    q_r=q r^(sigma-1),                                (QPU2.1)

after absorbing the constant phase offset and its positive scaling
into kappa. The accelerated velocity transforms as

    v+qt e_1=(v_0+q t_0 e_1)
                  +r[v'+q_r t' e_1],

so its constant shift and dilation can also be absorbed into kappa.
Time/velocity reflection may change the signs of a,q, which are
unrestricted. Unlike historical QPH, no bound on q_r is needed here.

If the structural estimate failed for class (QPU1.1), this construction
would give actual raw residual laws Q_n with that class, parameters
(a_n,q_n), and convergence to the SAME actual LSP law Q. The limit has
two positive initial tags and the immutable Borel spatial label

    I=chi(t,X_t),  dt times Q-almost everywhere.

The original limiting velocity has zero symmetric-truncation drift
and the original actual stable characteristics. No Markov property or
class formula for the limiting coefficient is assumed.

At the raw level put

    Y_n=X_1+a_n t+(q_n/2)t^2,
    W_n=V_1+a_n+q_n t.

The state (Y_n,W_n,V_perp) is an autonomous strong Markov family:
Y_n'=W_n, W_n has deterministic drift q_n and the original jumps,
and its jump density is kappa_n(Y_n,W_n-a_n,V_perp,w). This follows from the
literal additive-baseline and finite accepted-residual construction.
It is the Markov structure used below, and it is retained only before
the limit. A separate ORIGINAL-v_1 or physical-time argument would
destroy it; the full accelerated velocity is already in this state.

## QPU3. Bounded parameters: a positive clock with actual drift retained

First suppose (a_n,q_n) has a bounded subsequence. Pass to limits a,q.
Restart at one deterministic interior physical time, absorb its phase
offset and the term q_n t_0 into the phase origin and affine slope,
and call the elapsed time t again. By actual full phase support, both
limiting tag branches give positive mass to one common small phase box
centered near X=0 and V=(1-a)e_1. Choose its boundary to have zero
limiting mass. Restricting at this known time preserves the actual
future characteristics and gives convergent raw restricted sublaws.

On a short interval, use y=Y_n as the clock, and choose a global smooth
increasing diffeomorphism h:R->R equal to W^2/2 on a compact positive
W interval [m,M]. Its derivative is bounded above and below globally.
Set

    E_1^n=h(W_n)-q_n y,    E_perp^n=V_perp.

Kill in a FIXED E-ball D whose inverse image stays strictly inside
[m,M] for the chosen clock interval, for every large n. In y-time the
original W drift is q_n/W and the even jump density is
kappa_n(y,W-a_n,V_perp,w)/W. The deterministic terms in the transformed
coordinate cancel:

    partial_y[h(W)-q_n y]+h'(W)q_n/W=0.

DMT, coupling_smooth_velocity_coordinate_maximal.md, retains the exact
transformed truncation drift and proves the uniform local stable
maximal bound at EVERY order 0<sigma<2. In particular the non-even
transformed kernel is not treated as if its compensator drift vanished.
The strong-Markov Y-clock and invertible W-to-E change give the
consistent killed E family required by DMT4.

The vector arrival coordinate is U=(physical elapsed time,X_perp).
Its additive transport is

    G_n(y,E)=(1/W, E_perp/W),
    W=h^-1(E_1+q_n y).

On the retained region h'(W)=W and

    det D_EG_n=-W^(-(d+2)).                          (QPU3.1)

Thus its first two E derivatives, inverse derivative and clock-time
variation are uniformly bounded along the convergent parameter
subsequence. DMT4 gives uniform Fourier-TV decay for the killed
arrival measures and hence smooth U densities at every positive
elapsed clock interval.

The clock starts at the known-time initial Y value, which may vary
slightly across the common phase box. Choose the terminal plane
interval separated from all initial Y values by a positive amount.
Uniform Fourier bounds may then be integrated over the initial tagged
mixture, including its starting arrival coordinate. Positivity of W
gives a compact deterministic physical-arrival buffer.

## QPU4. The bounded-parameter killed limit is the actual Q marginal

The relevant physical transformed path is

    E_1^n(t)=h(V_1^n(t)+a_n+q_n t)
                 -q_n[X_1^n(t)+a_n t+(q_n/2)t^2],
    E_perp^n(t)=V_perp^n(t).

It converges in J1 on compact time intervals to the corresponding
expression with a,q and Q. Y_n converges uniformly there. Use the
generic ball-radius argument of ASC4--5 and QPH4: the unrestricted
first hitting time of a selected Y-plane is defined independently
of the killing radius; Fubini chooses one radius avoiding atoms of
the relevant prefix maximum for almost every plane and for both tags.
Pathwise countability excludes planes reached at a velocity jump.

On a strict surviving prefix, the clock is biLipschitz and the arrival
has a strict boundary margin, so the prelimit arrival and endpoint
converge. Conversely, any prelimit surviving arrival lies in the
compact physical-time buffer. Its limiting prefix stays in the closed
E-ball, and the positive clock speed forces the same first plane hit.
The only failure of strict survival is equality of the prefix maximum
with the chosen radius, excluded by the generic-radius choice. This
identifies the limiting Fourier measure with the SPECIFIC killed
arrival marginal of Q, not an arbitrarily selected clock law.

Pathwise change of variables dy=W dt transfers LSP's exact tag to
the arrival law for almost every plane. In arrival coordinates it is

    I=chi(t_0+tau_y,
          y-a tau_y-(q/2)tau_y^2, X_perp(tau_y)),

with the harmless restart phase offset restored if it was not normalized
to zero. Hence the two smooth killed U densities are segregated.

They both have full support on one common open U-ball. The map
E->(1/W,E_perp/W) is a local diffeomorphism by (QPU3.1). Prescribe
small smooth clock-velocity perturbations with a strict E-domain margin
and vary their integrated arrival vector over a small ball. In physical
time their original velocity centers are W-a-qt in the first component
and E_perp in the others, hence Lipschitz on the retained positive
clock interval. The original actual stable tube lemma pays positive
probability under each initial tagged sublaw of Q. This support step
uses Q's actual characteristics, not Markov uniqueness of the limit.

Two continuous nonnegative densities with full support in a common
open ball have intersecting open positivity sets. Their separation
therefore contradicts LSP.

## QPU5. Every unbounded parameter sequence has the same contradiction

If the parameters are unbounded, pass to a subsequence with

    L_n=|a_n|+|q_n|->infinity,
    c_n=a_n/L_n->c, d_n=q_n/L_n->d, |c|+|d|=1.

The complete argument is QLP1--5 in
general_closure_quadratic_large_parameter.md. Choose a physical
interval where b(t)=c+dt has one nonzero sign epsilon. Its exact
positive clock, transformed velocity and renormalized arrival are

    y=epsilon Y_n/L_n,
    E_1^n=(c_n+d_n t)V_1+V_1^2/(2L_n)-d_n X_1,
    E_perp^n=V_perp,
    U_1^n=L_n[t-T_n(Y_n/L_n)], U_perp^n=X_perp,

where T_n is the local inverse of c_n t+d_n t^2/2. The globally
monotone extension in QLP2 makes the complete receiver map invertible
and excludes its false quadratic branch. The transformed kernel is
closed and Markov by the raw autonomous construction and clock change.
Explicitly, at fixed y,E,

    W_n=L_n h^-1(c_n^2/2+d_n epsilon y+E_1/L_n),

so the entire accelerated velocity (W_n-a_n,E_perp), and the full
receiver law, are determined by (y,E). Arbitrary measurable dependence
on that longitudinal argument is therefore allowed in this alternative.

DMT pays its actual truncated drift uniformly, with bound
C r^(2-sigma)/L_n. The arrival transport has a uniformly invertible
derivative, with determinant -B_n^(-(d+2)/2) in QLP3. Thus the same
uniform killed Fourier estimate holds at every stable order.

QLP4 proves that fixed E-confinement bounds U, X and V uniformly and
forces arrivals O(1/L_n) from deterministic physical times. Its
generic-radius argument identifies the exact confined Q marginal,
whose limiting coordinates are

    E_1=b(t)V_1-dX_1, E_perp=V_perp,
    U_1=-X_1/b(t), U_perp=X_perp.

The spatial change is invertible. Both tagged confined spatial laws
have smooth densities and common open support by the original actual
tube construction, while LSP separates them at almost every time.
This is again a contradiction. All signs and all relative rates of
a_n and q_n are included; there is no unhandled infinite-curvature
or infinite-slope case.

## QPU6. Structural uniformity and exact limitations

Every sequence of real parameter pairs has either a bounded convergent
subsequence or an unbounded subsequence handled by QPU5. Constants
within a bounded subsequence may depend on its finite limiting
parameters; this is harmless in the qualitative compactness
contradiction. An alleged failure of a single structural oscillation
improvement would itself supply one such sequence, and both
alternatives have just been excluded. The audited sharp-failure
bridge consequently returns structural alpha,C uniformly in a,q.

The result strictly strengthens historical QPH: it removes its
sigma>=1 restriction and its extra bound |q|<=B, and allows arbitrary
dependence on the full accelerated velocity. At q=0 it includes ASC's
scalar affine-phase coefficient class with arbitrary velocity dependence.
That historical proof
is preserved, with its former scope, rather than silently rewritten.

This theorem does NOT allow an additional independent physical-time
argument, an additional ORIGINAL-v_1 argument when q!=0, arbitrary
nonlinear moving phases, or unrestricted
(t,x,v)-dependence. Those additions leave hidden variables in the
clock's receiver kernel and are not paid by these arguments. The
authoritative unrestricted question remains unresolved.
