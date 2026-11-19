# VSL32: a common velocity-only envelope law with a sharp source

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: auxiliary actual-law and native-source theorem; independent audit
requested. No communication or target Hölder theorem is claimed.

The velocity-only envelope keeps ORIGINAL x and transports it by an
actual retained minimizing velocity. Its full stable selector has the
same sharp source as UGL32, independent of the velocity penalty b. A
finite inner cutoff costs C b r^(2-sigma), which disappears at each fixed
b before any native limit. A common physical strong Markov family is
selected from the FULL-law source funnels before entrance tags are
introduced. Thus a tagged relaxed-control limit is not silently declared
to be a common kernel.

## 1. Exact inputs and provenance

The source calculation extends the same-contact UGL32 argument from
`native_subcritical_growth_compatible_source_law.md`, frozen blob
`5c721217102b734b832735f360707121a55f0c78`. Its existing independent
audit was read. The native fields are the exact ZBU32 inputs in
`native_zero_birth_union_source_budget.md`, blob
`13364903477669cc33c67f721b252a011b191c57`, with audit
`8cdb95cbcb92dc3cb72bc585b2434829d8358900`.

The fixed-cutoff deterministic source-preserving selection uses the
argument of CSF32, `receiving_common_source_preserving_semiflow.md`,
blob `7deacba38263020664c093587e68cb0196f023f1`, independently reviewed
in `audits/native_audit_common_source_preserving_semiflow.md`, blob
`4e926a624486eb55e02ff297cb6157466f87df66`. Its compact-path proof also
allows a bounded continuous SIGNED running term; positivity is needed
only for the subsequent uniform full-source passage.

Related older actual laws were checked explicitly:

- CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, and its full audit
  `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`, ALREADY give a common
  full-row exact-kinetic classical folded law paying the original
  absolute curvature and transport at the actual center. Those are
  not newly supplied by taking a sharp Moreau limit here. The present
  distinction is the finite-b velocity-only contact construction,
  its monotone winner drift, and its b-independent source ledger.
- JSE, `research/2026-11-04-window/core_joint_stable_envelope_actual_law.md`,
  blob `e63712914b06e38720522aef1134762d1bae7f0c`, and its audit
  `6965536c7eedffd1a595c1b169c36bce0575ef7e`. JSE uses a compatible
  full-phase envelope and X'=C; it does not construct the winner
  transport below.
- NSE's velocity-only winner construction uses an auxiliary Brownian
  center and has a penalty-dependent source. The present extremal
  full stable row removes that adverse source term.

Cardona--Kapitanski, *Semiflow selection and Markov selection theorems*,
arXiv:1707.04778v2, Theorems 7 and 15 and Sections 3.1--3.6, were read
in the primary PDF on 19 November. Their path space is continuous.
Section 5 below therefore gives the needed càdlàg, retained-control
version of the discounted-functional argument rather than importing
their continuous-path theorem unchanged.

Primary: https://arxiv.org/pdf/1707.04778

## 2. Classical fields, original contacts, and the exact scalar source

Write nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Fix a finite classical stage,
a finite collection of globally nonnegative fields h_i(t,x,v), b>0,
and epsilon>0. On a source region they satisfy

    (partial_t+v.grad_x)h_i+L_(k_i)h_i <= A-R_i,
    lambda<=k_i(t,x,v,w)<=Lambda,   k_i(w)=k_i(-w),    (VSL1)

where R_i>=0 is a continuous original action cost. R_i=0 suffices for
the native application. Each h_i is C1 in (t,x), C2 in v, and on
compact (t,x) sets has locally uniform receiving growth

    h_i(t,x,v)<=C(1+|v|^p),   p<beta<min(1,sigma).    (VSL2)

The finite-stage constant can depend on the stage. All receiving
values of h_i are retained. The original rows may depend on i;
the native instance has one shared k_j. Define

    U_i(t,x,c)=inf_v [h_i(t,x,v)+b|c-v|^2],
    U=min_i U_i,
    A(t,x,c)={(i,v):h_i(t,x,v)+b|c-v|^2=U(t,x,c)}.   (VSL3)

U is continuous, locally Lipschitz in (t,x,c) at the fixed stage,
nonnegative, and has growth at most (VSL2) in c. True actions form a
nonempty compact set and a closed graph. On a compact set of centers
all actions are contained in one compact velocity set. Every action
satisfies

    |v-c|<=sqrt(U/b).                                (VSL4)

Keep x unchanged in every contact and every receiver. At an action
(i,v), let d=c-v and set

    G_w=h_i(t,x,v+w)+b|d|^2-U(t,x,c+w)>=0,
    a_w=delta_w^2 U(t,x,c),
    B_w=delta_w^2 h_i(t,x,v),
    g_w=G_w+G_(-w)=B_w-a_w>=0.                       (VSL5)

Here delta_w^2 acts on v or c as appropriate. Define the COMMON
state-only even row

    rho(w)=min(|w|^2,1),
    q_U(t,x,c,w)=(Lambda+lambda)/2
       -(Lambda/2)a_w/sqrt(a_w^2+epsilon^2 rho(w)^2).
                                                               (VSL6)

Then ell=lambda/2<=q_U<=u=Lambda+lambda/2. The row is continuous
in physical state for every nonzero w, even at contact ties. It
does not use an action, an entrance tag, or a conditional tag law.

For a<=B and g=B-a>=0, put q*=ell if a>=0 and q*=u if a<0.
For every k in [lambda,Lambda], direct separation of the cases
a>=0, a<0<=B, and B<0 gives

    q*a-kB <= -(lambda/2)|a|-lambda g
            <= -(lambda/4)(|a|+|B|+g).              (VSL7)

The regularization raises q*a by at most (Lambda/2)epsilon rho.
Using the same fixed original branch as an endpoint competitor,

    U(t+dt,x+dt v,c)-U(t,x,c)
              <= dt (partial_t+v.grad_x)h_i+o(dt).   (VSL8)

Consequently, in the upper directional/branch sense,

    D_v U+L_(q_U)U+R_i
      +(lambda/8)(A_(h_i)+A_U+int g_w nu(dw))
           <= A+C_epsilon,
    C_epsilon=(Lambda epsilon/4)int rho(w)nu(dw).    (VSL9)

A_f denotes the full absolute paired-curvature integral. At a
nonsmooth U this formula is first used on finite inner truncations
as follows, not as an unjustified pointwise generator formula.

At an original minimizing velocity, the lower quadratic support
gives B_w>=-2b|w|^2. If only |w|>r is retained, removing the original
inner generator costs at most

    e_r=Lambda b int_(|w|<=r)|w|^2 nu(dw)
       =Lambda b |S^(d-1)| r^(2-sigma)/(2-sigma).     (VSL10)

Thus (VSL8) has the precise finite-cutoff upper bound

    D_v U+L_(q_U)^(>r)U+R_i
      +(lambda/8)(A_(h_i)^(>r)+A_U^(>r)
                         +int_(|w|>r)g_w nu(dw))
           <= A+C_epsilon+e_r.                      (VSL11)

There is no cutoff of large marks. At fixed r all displayed terms
are continuous and bounded on a compact contact graph. The
nonnegative full costs may be infinite at an individual center;
the actual-law estimate will make them finite almost everywhere
in its occupation measure. No bound on a Hessian of U is assumed.

## 3. Full-clock localization and finite-cutoff actual laws

Choose a compact source experiment and a smooth chi in [0,1], equal
to one on a smaller open region K and compactly supported where
EVERY true action in (VSL3) lies in the source-valid region of
(VSL1). Include physical time in the state Y=(Theta,X,C). Take a
slightly larger fixed finite physical time interval on which chi
vanishes near the terminal boundary. Use the full-clock dynamics

    dTheta_s=chi(Y_s)ds,
    dX_s=chi(Y_s) int v mu_s(di,dv)ds,
    C has jump intensity chi(Y_(s-))q_U(Y_(s-),w)nu(dw),           (VSL12)

where mu_s is supported on A(Y_s) whenever chi>0. No Brownian
component or additional drift in C is allowed. The time marginal
of the relaxed-control measure is ds. At chi=0 the WHOLE state
freezes; allow all actions in the fixed compact action set there,
since their multiplied drift and cost are zero. This makes the
admissible state/action graph closed across the localization
boundary. One may put a cemetery action on each frozen path.

For r>0 construct the finite-rate law with the mark set |w|>r.
Between proposed jumps C is constant. The source-preserving
semiflow construction of CSF32 applies to (Theta,X) with action
velocity (chi,chi v) and the every-subinterval inequality

    U(Y_b)-U(Y_a)
      +int_a^b chi [L_(q_U)^(>r)U+R_i
             +(lambda/8)(A_(h_i)^(>r)+A_U^(>r)+int_(|w|>r)g nu)]dmu ds
          <=(A+C_epsilon+e_r)int_a^b chi ds.          (VSL13)

The term L_(q_U)^(>r)U is signed but bounded and continuous on
the compact support. CSF's Euler proof uses (VSL8) before taking
any relaxed-control limit and needs continuity, not positivity,
of that finite-cutoff running term. In particular, an arbitrary
convexified sliding trajectory that violates (VSL13) is excluded.
Its compact path/control funnels are shift- and splice-stable on
every subinterval. The discounted selection gives one common
no-jump semiflow, with retained actions, for every starting
(Theta,X,C). The parameter C is part of the physical state and
is constant during this semiflow segment.

Interlace these selected flows with proposals of constant rate
u nu{|w|>r}, marks distributed proportionally to nu on that set,
and independent uniforms. Accept a proposal w at Y if the uniform
is at most chi(Y)q_U(Y,w)/u. This yields one actual state kernel
before any tags. Compensation of the jump increments of U cancels
the signed generator term in (VSL13). Hence

    U(Y_s)+int_0^s chi [R_i+(lambda/8)(A_(h_i)^(>r)
                       +A_U^(>r)+int_(|w|>r)g nu)]dmu da
       -(A+C_epsilon+e_r)int_0^s chi da              (VSL14)

is a supermartingale in the full state/control filtration. In
particular this is a CONDITIONAL source ledger, not only an
entrance expectation. Literal jumps and their full receiving
values are used, including a jump that leaves K or the support
of chi. At such a jump the post-jump state is the actual state;
only subsequent motion is slowed or frozen.

## 4. Remove the inner cutoff at fixed stage and fixed b

The drift chi int v dmu is bounded because the active contact
graph over supp chi is compact. The upper stable row bound gives,
for every bounded stopping time s and R>0, the usual conditional
maximal estimate

    P(sup_(a<=h)|C_(s+a)-C_s|>R | F_s)
                         <=C u h R^(-sigma).         (VSL15)

The estimate follows directly by separating jumps larger than
R/2 and applying the square-martingale inequality to the smaller
compensated jumps. Symmetry removes the truncated compensation
drift. It holds uniformly in r and in admissible controls.
Together with bounded slow drift it gives tightness in the
càdlàg state space and the local weak topology of relaxed-control
measures. It also gives uniformly bounded beta moments of the
center supremum on finite operational horizons. Since p<beta,
(VSL2) makes U(Y_s) uniformly integrable, including literal exit
jump values. Time and position remain in the chosen compact
experiment until they freeze; large C receivers remain uncut.

Pass to a joint subsequential law. The closed active graph and
the fixed ds time marginal identify the retained controls as
true contacts at almost every active time. For a smooth compact
state test f, the full martingale generator is

    G_mu f=chi [partial_Theta f+(int v dmu).grad_X f
                                +L_(q_U) f].         (VSL16)

The large-mark part passes by continuity of q_U at every nonzero
mark. The deleted small-mark part is at most
C||D_C^2 f|| r^(2-sigma), uniformly in state and control. Thus
(VSL16), with the FULL q_U, is the actual martingale problem.
There is no unrecorded continuous covariance or first-order
correction. The action density can be taken predictable: the
cumulative relaxed-control measure is continuous and adapted,
and its Lebesgue density has a predictable version.

For any fixed annulus the nonnegative costs in (VSL14) pass with
past measurable tests; then expand annuli monotonically. Full
cost integrands are lower semicontinuous on the active graph by
Fatou, even when A_U or the gap integral is infinite at some
centers. Endpoint U passes by its continuity and uniform
integrability. Also e_r->0 at this fixed b. Consequently the
full process

    M_s=U(Y_s)+int_0^s chi K(Y_a,mu_a)da
                    -(A+C_epsilon)int_0^s chi da,
    K(Y,mu)=int [R_i+(lambda/8)(A_(h_i)+A_U+int g_w nu(dw))]dmu
                                                               (VSL17)

is a supermartingale. One first passes conditional inequalities
at deterministic times using bounded continuous past cylinders.
There are no deterministic jump times: (VSL15) applied to each
fixed jump size proves this. The resulting càdlàg supermartingale
is of class D on each bounded horizon. Indeed its nonnegative
accumulated cost is bounded by an integrable terminal accumulated
cost, and endpoint U is uniformly integrable on that horizon.
Optional sampling therefore gives the same ledger at all bounded
stops. This also proves finiteness of the full original and
envelope curvatures in the actual occupation measure.

This step alone gives a full actual law. It does NOT by itself
make a tagged weak limit a common physical kernel. The following
selection step is essential.

## 5. A common physical strong Markov family with retained source

Here is the selection detail needed for the jump setting. Work
on the joint canonical space of a càdlàg physical state Y and a
locally finite relaxed-control measure with fixed time marginal.
For each initial physical state y, let F(y) contain ALL joint
laws satisfying:

1. the initial state is y, the active-control support is (VSL3),
   and the full-clock identities in (VSL12) hold;
2. every smooth-test martingale problem (VSL16) holds in the
   full state/control filtration;
3. the full every-conditional-source process (VSL17) is a
   supermartingale on each bounded horizon.

The fields, b, epsilon, chi, and q_U are fixed throughout this
definition. These funnels are nonempty by Sections 3--4 and
convex because all defining conditional identities/inequalities
are linear in the joint law. They are compact. The tightness,
closed-contact, smooth-test, uniform-integrability, and
nonnegative-cost arguments in Section 4 apply to any sequence
in F(y), and uniformly for y in a compact set. Thus their graph
is closed, with uniform compactness on compact entrance sets.
The closed-hit sets of the multifunction are Borel: intersect
with successive compact entrance sets, use compactness to pass
convergent entrance sequences, then take their countable union.

Disintegrating a member of F(y) at any bounded stopping time in
the JOINT filtration gives a future member of F(Y_tau) almost
surely. This follows by optional sampling of the smooth-test
martingales and (VSL17), by the local active-control condition,
and by subtracting the accumulated prefix cost. Conversely,
splicing any measurable choice of future laws in F(Y_tau) into
the prefix preserves these same local martingales, active
contacts, and supermartingales. The state is the right-hand
post-jump Y_tau and the already realized jump belongs to the
prefix. No boundary value or exit height is reset. These
disintegration and reconstruction statements also hold at
unbounded finite stops by localization.

Choose a countable multiplicative measure-determining family
of bounded continuous functions f on the physical state space
and all positive rational lambda. Successively maximize on
F(y) the linear functionals

    J_(lambda,f)(P)=E_P int_0^infinity e^(-lambda s)f(Y_s)ds.
                                                               (VSL18)

Each functional is continuous for weak joint laws: a càdlàg
path has at most countably many discontinuities, so integration
in s makes the bounded functional continuous under local
Skorokhod convergence; its discounted tail is uniformly small.
The measurable maximum argument gives nonempty compact nested
maximizer funnels F_n(y). They retain the same disintegration
and reconstruction properties. To verify this directly, split
the functional at tau into its prefix and e^(-lambda tau) times
the conditional future functional. If the conditional future
failed to maximize on a positive-probability set, paste a
measurable maximizing future there. This increases the entrance
functional and contradicts maximality. The same prefix formula
proves reconstruction for maximizing futures. Apply this at
each finite stage of the nested selection.

Let F_infinity(y)=intersection_n F_n(y). It is nonempty compact
and measurably selectable. For any two joint laws in this
intersection, all discounted PHYSICAL one-time expectations
agree. Uniqueness of the Laplace transform, followed by right
continuity of s->E f(Y_s), makes their physical one-time
marginals agree for EVERY s>=0. Denote these marginals p_s(y,.)
(and include physical time in y).

One-time equality alone would not identify a path law. Here
disintegration supplies the missing step. The future joint law
conditional on the entire joint F_tau belongs to F_infinity(Y_tau)
almost surely, by countable intersection of the preceding
maximizer assertions. Therefore, for every r>=0,

    E[f(Y_(tau+r)) | F_tau]=int f(z)p_r(Y_tau,dz).     (VSL19)

Iterating (VSL19) gives every finite-dimensional PHYSICAL
distribution. Càdlàg coordinate cylinders determine the physical
path law. Consequently all members of F_infinity(y) have one
and the same physical path law P_y, and their physical conditional
future law, even given retained-control history, is P_(Y_tau).
Choose any measurable joint witness in F_infinity(y). Its physical
projection is a Borel common strong Markov family. The control
witness need not be unique and no false uniqueness of controls
is claimed. All full original costs remain under that witness.

This is the càdlàg retained-control version of the primary
discounted-resolvent selection argument. It is selected before
introducing any immutable entrance tag. Mixing arbitrary births
or adding their entrance colors therefore preserves the same
physical conditional future kernel at equal physical states.
It is stronger than selecting separate witnesses after mixing
tagged limits. No uniqueness or density of this kernel is asserted.

## 6. Honest source exits and complete receiving-gap payment

After selecting the full common law, take its actual first exit
tau from the smaller source region K where chi=1. Before tau,
physical time equals elapsed time. Optional sampling of (VSL17)
gives, for every bounded stop theta<=T wedge tau,

    E U(theta,X_theta,C_theta)
      +E int_0^theta int [R_i+(lambda/8)(A_(h_i)+A_U
                                      +int g_w nu)]dmu dt
       <=E U(0,X_0,C_0)+(A+C_epsilon)E theta.         (VSL20)

The actual post-jump U is used if theta is an exit jump. This is
not a killed profile. Subsequent continuation from the actual
exit, using any common chosen kernel, does not alter (VSL20).

For a literal gap sum, mark each actual jump by an independent
draw of its predictable pre-jump contact action from mu_t. This
enlargement leaves the physical law unchanged. Since q_U<=u,
evenness and g_w=G_w+G_(-w) give

    E sum_(0<s<=theta) G_(Delta C_s)
       <=C_gap [E U(0)+(A+C_epsilon)E theta],
    C_gap=4u/lambda.                                  (VSL21)

Indeed (lambda/8)int g nu=(lambda/4)int G nu controls
(lambda/(4u))int q_U G nu. The sum includes a literal exit jump.
The sum is meaningful by monotone convergence of nonnegative
marked gaps and the full compensator. Different pre-jump actions
may have different gaps; they are retained rather than replaced
by an unproved common receiver.

The winner displacement has a separate useful pathwise bound:

    X_t=X_0+int_0^t C_s ds+E_t,
    |E_t|<=b^(-1/2)int_0^t sqrt(U_s)ds.              (VSL22)

On paths with U_s<=H through t, |E_t|<=t sqrt(H/b).
Without a fixed height stop, (VSL20) gives

    E|E_(T wedge tau)|
       <=T sqrt([E U(0)+(A+C_epsilon)T]/b).           (VSL23)

No state modulus or path Hellinger estimate enters these bounds.

## 7. Exact native instantiation and source-independent sharpening

Take the TWO ZBU32 original fields h_i,j at their exact anchors
(x_i,v_i), with same original row k_j and R_i=0. Keep all their
cutoff and growing receiving tails. At fixed b>=1 use (VSL3),
so every original contact has EXACTLY the center position x.
The zero-penalty own-anchor competitor gives

    E U_j(0)<=2 delta_j/alpha,
    B_j(T)=2 delta_j/alpha+(A_j+C_epsilon)T.           (VSL24)

A_j is exactly ZBU7. In particular

    limsup_(j->infinity)B_j(T)<=C_1 T

at each fixed alpha, uniformly in b>=1. The full curvature and
gap estimates (VSL20)--(VSL21) use this budget. At true original
contacts, ZBU11 then gives O(alpha T)+o_j(1) for the original
absolute paired curvature A_Wj and |T W_j|. These are contact
costs, not automatically costs at the center velocity C.

The all-contact source geometry and honest growing-box exits
are valid here. On |x|,|c|<=3R_j/4 the zero-penalty competitor
has size <=C_alpha(1+R_j^(2alpha)); hence every minimizing v
differs from c by <=C_alpha R_j^alpha/sqrt(b)<R_j/8 for large j.
Original x is unchanged, so all true source contacts lie inside
the original source box. Construct the full law with a cutoff
supported there, then exit honestly from |x|,|c|<R_j/2.

For any beta with 2alpha<beta<min(1,sigma), (VSL15) gives a
uniform beta moment of the stopped center supremum. Equations
(VSL22)--(VSL23), concavity of the beta power, and the stopped
source budget give the same for the stopped position supremum.
Thus P(tau_j<=T)<=C_beta R_j^(-beta). The literal exit-height
estimate of ZBU applies with this position moment as well: the
cutoff contribution is O_alpha(M_j), the remaining growth is
O_alpha(1+|X|^(2alpha)+|C|^(2alpha)), and exit forces a center
supremum >=R_j/2. Its expected literal exit height is bounded by
C_alpha[R_j^(alpha-beta)+R_j^(2alpha-beta)+R_j^(-beta)] and tends
to zero. This argument retains the actual overshooting velocity
and does not introduce a fixed height cutoff.

Fix H,L and choose, BEFORE alpha and j vary,

    2sqrt(H/b)<=exp(-L),   equivalently b>=4H exp(2L). (VSL25)

Any two candidates of penalty at most H at one center have the
same original x and original velocity separation <=exp(-L).
The same is true of a literal shifted pre-jump contact and a
post-jump contact. ZBU's same-time UNIT sharp modulus and its
global O(alpha) barrier derivative therefore give precisely
the low-color uniqueness and live-flip bound of ZBU16--18, with

    gamma_(alpha,j)
      =[2exp(-c_0 alpha)-1-exp(-alpha L)-2delta_j]/alpha
           -2H-C_B exp(-L),
    gamma_* = L-2H-2c_0-C_B exp(-L).                 (VSL26)

In particular at most one separate U_i,j can be <=H. The
initial low active color is its immutable anchor tag. Every
low-to-low color change at a jump with BOTH centers still live
costs at least gamma_(alpha,j) in the full gap sum. The low
comparison is not applied to an arbitrary exit jump; that
jump remains in (VSL21) and its exit event is charged separately.
Continuous color changes force a low tie or a high excursion.

For gamma_*>0,

    limsup_(alpha->0) limsup_j P(retention failure by T)
          <=C_1 T [1/H+2C_gap/gamma_*].              (VSL27)

The key quantitative difference from the bump-ratio system is
that (VSL25) has NO b-dependent source penalty in (VSL24) or
(VSL27). The approximation core r was sent to zero at fixed b,
not chosen as a physical communication scale. The exact law
keeps every mark after that limit. One may therefore sharpen
the pathwise drift error in (VSL22) by choosing b large without
paying an artificial rate b^(sigma/2) or r^(-sigma) in the
source. Other possible communication constants may still
depend on b, and no favorable uniformity of those constants
has been proved.

## 8. Two additional structural facts and the remaining obligation

At fixed (t,x), b|c|^2-U(t,x,c) is convex: it is the supremum
over (i,v) of the affine functions 2b c.v-h_i(t,x,v)-b|v|^2.
Thus the active-velocity graph is monotone:

    (v-v').(c-c')>=0

for actions at c,c'. This does not imply a Lipschitz winner or
nondegenerate derivative; flat regions and ties are possible.

If two active velocities v_1!=v_2 occur at one center, the two
upper quadratic branches give

    delta_w^2 U <= 2b|w|^2-2b|w.(v_1-v_2)|.          (VSL28)

On a fixed cone and sufficiently small radii the negative part
is at least a positive multiple of |w|. Therefore A_U=+infinity
at that center whenever sigma>=1. The retained A_U cost in
(VSL20) excludes distinct-velocity ties for almost every actual
active occupation time at those orders. This is not a global
pointwise contact-uniqueness theorem; ties of colors at the
same velocity are separately excluded only in the native low
region. For sigma<1 the curvature integral does not exclude
these velocity ties.

The open gate is quantitative communication or common capacity
for THIS common full-row law, or a source-sensitive substitute.
It has bounded stable comparability, exact original-position
winner transport, a monotone velocity graph, and arbitrarily
small winner error on retained low paths. These properties do
not by themselves prove endpoint density, spatial overlap, or
communication with mass larger than (VSL27). A forecast
X_t+(T-t)C_t has stable jumps plus the small winner error, but
conditioning its velocity row can differ between populations;
no generic forecast-density theorem is being imported.

Next test: exploit the common physical kernel and monotone
winner graph to obtain a spatial W-infinity/occupation coupling
uniform as b sharpens, while comparing its actual retained
mass with the explicit source error (VSL27). Independent cone
drift laws, finite-annulus communication with a divergent core
cost, and mere positive support do not meet that obligation.
