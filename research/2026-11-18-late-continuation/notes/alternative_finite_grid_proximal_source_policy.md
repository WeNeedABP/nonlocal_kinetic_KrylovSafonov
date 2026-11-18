# A finite-grid true-source policy without unique proximal minimizers

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **FGP31**, version 2. Version 1 is preserved under `../versions/`.
Status: complete finite-grid actual-law construction and source budget;
independent audit requested. No continuum-grid or overlap claim.

This is an actual-law companion to VPJ31's lower-test statement. It
never applies Dynkin's formula to a nonsmooth proximal envelope.
Instead it follows one translated ORIGINAL smooth field during each
grid interval and reselects a near-minimizer at the next grid time.
The reselection gives a nonnegative height-drop reserve, up to a
prescribed summable deterministic near-minimization error.

## 1. Exact inputs and the continuous-row realization used

Use PJL31 v2,
`alternative_compatible_proximal_stable_center_lift.md`, blob
`f1617115dd5b8abf30d52d03d140a15eb4926d56`, and VPJ31 v1,
`alternative_compatible_envelope_lower_test_viscosity.md`, blob
`cf2a1ab671e7e75bca96cd59217ec137a1c1a9c7`.
The original h>=0 is a fixed classical field, smooth enough for
the complete stopped jump formula, with receiving growth beta<sigma.
Its original increment-even row k is in [lambda,Lambda], and

    (T+L_k)h<=A-R,        R>=0,       A>=0.              (FGP1)

All source values below are at actual original phases. A local
source can be used by the honest stopping convention in Section 4.

Fix a positive smoothing epsilon and r_0(w)=min(|w|^2,1). Define
one continuous original-phase comparison row

    q_h(t,y,v,w)=(Lambda+lambda)/2
       -(Lambda/2) delta_w^2 h(t,y,v)
            /sqrt((delta_w^2 h(t,y,v))^2+epsilon^2 r_0(w)^2).
                                                               (FGP2)

It is even and lies in [lambda/2,Lambda+lambda/2]. As in PJL12,

    (T+L_qh)h<=A_epsilon-R-(lambda/4)A_h,
    A_epsilon=A+(Lambda/4)epsilon integral r_0 nu,
    A_h=integral |delta_w^2 h|nu.                       (FGP3)

The ACTUAL all-birth continuous-row realization is the interface
in CPB v2 Section 3,
`research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, and FPR Sections 5--6,
`research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md`,
blob `7c1ff7b4ed5a69584c75f81e158f04698308def3`. Both complete sources
were reread for this note. Their relevant scope is fixed continuous
generator, existence from every birth, and measurable conditioning
and pasting; no density or uniform Feller estimate is imported.

Explicitly, at each nonzero mark q_h is continuous. For compact
smooth phase tests its generator is continuous by domination with
r_0 nu. The full lower stable baseline plus finite perturbation
`lambda/2+(q_h-lambda/2)1_(|w|>rho)` has an actual interlacing law.
Its smooth-test generator error is O(rho^(2-sigma)); uniform stable
moments and tightness pass to the exact fixed continuous generator.
The inherited all-birth selection supplies a phase family to paste
at the finitely many grid times. No uniqueness is asserted.
The bounded-derivative localization and beta-moment passage for the
possibly unbounded h are retained in its stopped source formula.

## 2. Near-minimizers are selected without a uniqueness assumption

Fix delta,b>0 and one focus T_*. For free offsets a,d put

    H_(a,d)(t,x,c)=h(t,x-a-(t-T_*)d,c-d)+Q(a,d),
    Q(a,d)=|a|^2/(2delta)+b|d|^2,
    U=inf_(a,d)H_(a,d).                                  (FGP4)

Fix a finite deterministic grid 0=t_0<...<t_N=T and positive
errors eta_0,...,eta_(N-1). At every grid time choose a pair
(a_k,d_k) with

    H_(a_k,d_k)(t_k,X_(t_k),C_(t_k))
                        <=U(t_k,X_(t_k),C_(t_k))+eta_k. (FGP5)

This can be a Borel function of the current center. Enumerate the
countable dense set of rational offset pairs and choose the first
one satisfying FGP5. Continuity and the definition of the infimum
ensure that such a pair exists. Thus there is no appeal to a unique
minimizer, a differentiable selector, or a completed contact graph.

Set the original auxiliary phase at that birth to

    Y_(t_k)=X_(t_k)-a_k-(t_k-T_*)d_k,
    V_(t_k)=C_(t_k)-d_k.

Run the actual q_h kinetic family from this phase up to t_(k+1),
or an honest earlier stop. Define the center throughout this segment
by

    C_t=V_t+d_k,          X_t=Y_t+a_k+(t-T_*)d_k.         (FGP6)

Then X'=C, and every velocity mark of the auxiliary phase is exactly
the same center velocity mark. The center row on this interval is
the predictable admissible row q_h(t,Y_(t-),V_(t-),w). At the next
grid time only the auxiliary phase and offsets are reselected;
the center itself is NOT reset. A deterministic grid time has no
velocity jump under the dt jump compensator. Ordinary finite
pasting therefore gives one actual kinetic center law.

This law may retain the chosen offsets as hidden history. That is
permitted for this construction and must not be replaced by a
claim that the center has the pointwise row q_U of PJL11.

## 3. Exact height and reset-drop ledger

On each segment define

    H_t=h(t,Y_t,V_t)+Q(a_k,d_k)>=0.                     (FGP7)

The penalty is CONSTANT on the segment. The smooth-field formula
and FGP3 therefore give its actual drift bound, with no derivatives
of U and no penalty-scale commutator. At a reselection time t_k,
write H_(t_k-) for the old candidate's value and H_(t_k) for the
new candidate's value. Since U is below every old candidate,

    D_k=H_(t_k-)+eta_k-H_(t_k)>=0,
    H_(t_k)-H_(t_k-)=eta_k-D_k.                         (FGP8)

The initial value satisfies `H_0<=U(0,X_0,C_0)+eta_0`.
Pasting the finitely many smooth stopped formulas and retaining
the nonnegative literal final H gives

    E H_(T wedge tau)
      +E integral_0^(T wedge tau)[R(t,Y_t,V_t)
                                      +(lambda/4)A_h(t,Y_t,V_t)]dt
      +E sum_(performed resets k, 1<=k<N, t_k<=T wedge tau) D_k
       <=E U(0,X_0,C_0)+A_epsilon T+sum_(k=0)^(N-1) eta_k.
                                                               (FGP9)

If a stop occurs at a reselection time, the convention in Section 4
fixes which displayed reset is included. There is no hidden sink.
An already triggered source or center exit is processed BEFORE a
grid reselection at that same time, so such an unperformed reset
is not included. If the new grid image itself triggers the exit,
that performed reset and its drop are included.
For a genuine minimizer one may set eta_k=0 and D_k is the exact
nonnegative reset decrease, provided a legal measurable selector
has independently been chosen. The rational positive-error version
already suffices and avoids that additional selection assertion.

Let B denote the right side of FGP9. The source, full original
receiving curvature, and total reset-drop budget are uniform in
the number and spacing of grid times whenever the total eta is
bounded. Their constants have no delta or b derivatives. Their
entrance value is the ACTUAL proximal entrance U, which is not
assumed bounded independently of the penalty without a seed.

The same literal source calculation also pays absolute original
material work. Since `(Th)_+<=A+(Lambda/2)A_h` and the concatenated
height identity gives

    -E integral Th dt
       <=E U_0+sum eta_k+(q_+/2)E integral A_h dt,
    q_+=Lambda+lambda/2,

one has

    E integral |Th(t,Y_t,V_t)|dt
       <=E U_0+sum eta_k+2AT
                          +(Lambda+q_+/2)E integral A_h dt.     (FGP10)

The negative reset drops have the favorable sign in this estimate;
they are not an extra debit on the right side.

## 4. Geometry, honest stops, and exact remaining obligations

At EVERY live time, including all physical receiving marks,

    U(t,X_t,C_t)<=H_t,
    |C_t-V_t|^2<=H_t/b,
    |X_t-Y_t-(t-T_*)(C_t-V_t)|^2<=2delta H_t.            (FGP11)

The inequalities follow from the nonnegative original h and the
unchanged segment penalty. They do not require the auxiliary phase
to remain a current minimizer between grid times. In particular
at a bounded-height event one has

    |X_t-Y_t|<=sqrt(2delta H_t)
                           +|t-T_*|sqrt(H_t/b).

Thus the construction controls the original field at an actual
nearby auxiliary phase throughout each segment, not at a Gibbs
barycenter or a completed spatial gap.

If FGP1 holds only on an original open source region, stop when
the auxiliary phase first exits it, retaining the actual receiving
h plus Q at the overshoot. If a grid reselection chooses an image
outside that region, perform that one height reset and stop there;
include its D_k and eta_k in FGP9. Additional honest center-box
stops are allowed with the same literal H convention. The global
source version has no such source exit. Moment localization can
be removed at a fixed classical stage with global growth beta<sigma;
otherwise the localized theorem with its displayed boundary remains.

There is NO passage N->infinity in this theorem. Such a limit might
require a relaxed true-contact distribution and a closed source
constraint; neither the instantaneous q_U row nor contact support
has been proved here. Even at a fixed finite grid the two native
deficits generally produce different history-dependent center
rows. Their communication or overlap is unproved. The construction
does not transfer its paid source to the original tag law, Brownian
fans, or RTB's off-law characteristic bridge.

The completed gain is an actual, finite-grid, nonsmooth-envelope
source policy with full contact-piece curvature and material work,
without global proximal uniqueness and without differentiating U
at its Maxwell corners. The unrestricted target remains open.
