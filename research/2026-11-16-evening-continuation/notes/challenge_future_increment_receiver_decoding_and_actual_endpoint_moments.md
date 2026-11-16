# Future increment decoding and actual endpoint moment comparability

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **FIM**, version 1.
Status: actual-law source-conditioning countercalibration and a positive
endpoint-moment theorem in an explicit spatial-source class; author checked;
independent audit requested. The general CAO premise remains unproved.

The old-product OPF proof conditions on a full inherited path which is
independent of the fresh receiving velocity. That independence is special
to its path representation. Here a smooth scalar state-dependent stable
row, with genuine native Student product births and all tails, makes the
ENTIRE FUTURE INCREMENT PATH determine the fresh receiver exactly. This
is a full-tail random-receiver corollary of the older GFE5 activity-count
diagnostic, not a newly discovered path-singularity mechanism.

The same actual row nevertheless has a uniform positive endpoint moment
matrix on a fixed old-age strip for a suitable compact spatial product
source. The latter proof averages the velocity path using the genuinely
independent INITIAL POSITION. It does not condition the receiving velocity
against its future. Thus the obstruction concerns a proof disintegration,
not endpoint conditional moment comparability itself.

## FIM1. A smooth full-row actual law and genuine old product births

Fix 0<sigma<2 and 0<lambda<Lambda. Choose one smooth strictly increasing
function a:R->(lambda,Lambda), for example

    a(v)=lambda+(Lambda-lambda)[1/2+arctan(v)/pi].          (FIM1)

Let L be the additive symmetric sigma-stable process with Levy measure
nu(dw)=|w|^(-1-sigma)dw and zero symmetric-truncation drift. Independently
draw a genuine birth velocity V_* with the native Student density

    r(v)=c_r <v>^(-1-sigma),

and an initial position X_* with any prescribed compact probability law.
For each fixed v_*, form the continuous strictly increasing operational
clock

    C(u)=integral_0^u 1/a(v_*+L_z) dz,
    Theta(t)=C^(-1)(t),

and set

    V_t=v_*+L_(Theta(t)),
    X_t=X_*+integral_0^t V_z dz.                          (FIM2)

Because u/Lambda<=C(u)<=u/lambda, its inverse exists globally and
lambda t<=Theta(t)<=Lambda t. This is an explicit conservative weak
realization; no uniqueness theorem or hypothetical arbitrary-row existence
is invoked. Time change of the bounded-test stable martingale identity,
using dTheta(t)=a(V_t)dt, gives the physical velocity generator

    L_q f(v)=a(v) PV integral [f(v+w)-f(v)]nu(dw).         (FIM3)

Equivalently its jump compensator is a(V_(t-))nu(dw)dt. Symmetric annulus
compensation is zero, no continuous martingale is introduced, and X'=V
holds literally. Thus q(t,x,v,w)=a(v) is one smooth state row in the exact
full stable interval, including all large receiving marks. A physical-time
strong common-driver representation is not needed for this construction.

One may instead use a smooth birth-time density on a compact strip.
Condition on the actual birth time and apply FIM2 in relative age. Every
claim below is uniform over ages in one FIXED interval [a_0,b_0], with
0<a_0<=b_0<infinity. No age shrinks with a regularization or research index.

The row also contains the literal native product subchannel. With
g(v)=epsilon_0 r(v), choose epsilon_0 so small that

    g(v)r(z)<=lambda |z-v|^(-1-sigma).

The bound |z-v|/(<z><v>)<=2 supplies such a fixed epsilon_0. Marking
this subchannel on the unchanged actual jumps retains the complementary
row and all its feedback. In the conservative ground generator it has
the usual constant-rate reset; the original endpoint-weighted potential
is retained, exactly as in BWT7/APC1.

## FIM2. The future INCREMENT path recovers the receiver

For a positive age T, the observed path in this section is

    W_t=V_t-V_*,                 0<=t<=T.                  (FIM4)

It starts at zero. The initial velocity itself is NOT included in the
observation. The path contains the physical velocity jumps unchanged.

Let A_n={2^(-n-1)<|w|<=2^(-n)}, c_n=nu(A_n), and let N_n(t) count
the actual jumps in A_n before t. The finite count compensator is

    c_n A(t),          A(t)=integral_0^t a(V_s)ds.

The compensated count M_n=N_n-c_n A is a square-integrable martingale.
Conditional on the genuine initial sigma field, its bracket expectation
is at most c_n Lambda T. Consequently

    E[sup_(t<=T)|N_n(t)/c_n-A(t)|^2 | F_birth]
                                      <=4 Lambda T/c_n. (FIM5)

Since c_n is a positive constant times 2^(n sigma), sum_n c_n^(-1)<infinity.
Doob, Markov and Borel--Cantelli, first at rational error thresholds,
give

    sup_(t<=T)|N_n(t)/c_n-A(t)| ->0 almost surely.         (FIM6)

No independence of the annular counts is used. The upper bound is uniform
in V_*, so the assertion holds also for the random product receiver and
after conditioning on its birth time. All N_n are Borel functionals of
W alone; hence the full clock A is recoverable from W.

Cadlag right continuity of V and continuity of a give

    lim_(h down to 0) A(h)/h = a(V_*).                    (FIM7)

For a fully specified observation order, take n->infinity in FIM6 at
each fixed h_k=a_0 2^(-k-1), and only then take k->infinity. All these
times lie in every age interval of length T>=a_0. Applying the continuous
inverse of the strictly increasing a recovers V_* exactly.

Thus there is one Borel decoder D on increment-path space such that

    D((W_t)_(0<=t<=T))=V_* almost surely                 (FIM8)

for every fixed T>=a_0, and in fact from the same common short prefix.
The construction keeps the source product law, positive ages, all
coefficient feedback and every original tail.

Consequences:

1. The conditional law of V_* given its entire future increment path
   is a point mass, despite its strictly positive smooth birth density.
2. Increment-path laws for two different fixed receivers v_*,u_* are
   mutually singular, separated by the events {D=v_*} and {D=u_*}.
3. There is no positive uniform conditional lower density
   P(V_* in dv | W)>=c r(v)1_(|v|<=R)dv for any R>0 and c>0.
4. Increasing finite observations of these annular counts cannot retain
   such a lower density with a constant uniform in the observation index.
   Conditional expectations along the increasing sigma fields converge
   to those of the decoded receiver; a persistent positive diffuse
   component would contradict the limiting point mass.

The argument works for any strictly positive contrast Lambda-lambda,
however small. It is not an adverse large-contrast construction.

## FIM3. What this rules out in a two-mark argument

Changing a genuine old receiver changes the future small-mark intensity
a(V_(t-)). Thus one cannot hold the entire future increment path fixed,
retain its law with a structural lower likelihood, and then integrate
the original receiver density along spatial fibers. FIM8 rules out the
required conditional receiver minorization in this actual smooth example.

This statement does not invalidate compensation for selected physical
marks or the conditional maximal estimate after their actual receiving
states. Those arguments do not condition on the entire future path. Nor
does FIM8 say that V_* is recoverable from X_T, that V_T is determined by
X_T, or that the endpoint conditional moment matrix degenerates.

The next section proves the opposite endpoint conclusion for a genuine
class of spatial product sources under this very same feedback row.

## FIM4. A finite-channel endpoint velocity lemma

Here the following elementary lemma applies more broadly than FIM1.
Let an EXISTING original velocity law have the full predictable even
stable compensator in [lambda,Lambda], zero symmetric-truncation drift,
and a genuine initial receiving law with positive mass on [-R_*,R_*].
It may retain all its own history and coefficient feedback. Fix ages
T in [a_0,b_0]. There are constants R,c_*>0 such that, for each

    I_-=[-5/4,-3/4],        I_+=[3/4,5/4],

one original-law event E_-(T) or E_+(T) satisfies

    P(E_+(T))>=c_*,        P(E_-(T))>=c_*,
    sup_(0<=s<=T)|V_s|<=R,
    V_T in I_+ or I_-, respectively.                     (FIM9)

The constants depend only on a_0,b_0,lambda,Lambda,sigma,R_* and the
retained initial mass. They do not involve a coefficient modulus.

Proof. The full conditional maximal estimate from AJS/IFC is

    P(sup_(S<=t<=S+h)|V_t-V_S|>L | F_S)
                                  <=C Lambda h L^(-sigma).

Choose L_0 large enough that on |V_*|<=R_* the complete prefix up to
T-h remains in a fixed velocity compact with conditional probability
at least 7/8, uniformly for T<=b_0. Choose a fixed h<a_0/2 sufficiently
small for the following two short-time maximal estimates. Before the
first selected mark in [T-h,T-h/2], gate on departure velocity staying
within one unit of that retained prefix compact. Its failure probability
is at most 1/8.

At each live time label the finite physical mark ball

    |w-(u_i-V_(t-))|<1/16,      u_i=-1 or 1,

at a fixed density j_*>0 below the original jump density on the bounded
set of possible marks. The total selected rate ell_*>0 is constant
while the gate is live. Reduce j_* so ell_* h/2<=1/8. Stopped first-event
compensation, with the incoming gate, gives selected-jump probability
at least ell_*h/4 on the retained prefix. A jump causing departure exit
is included because it is selected from its pre-jump state.

After the actual receiving mark, apply the full conditional maximal
estimate for the remaining time, at most h, with radius 1/8. Choosing
h smaller if necessary makes success probability at least 7/8. Then
the endpoint lies within 3/16 of u_i, hence in I_i. The path remains in
one fixed compact, including the selected jump. Integrating the initial
receiver restriction and the three displayed success factors proves
FIM9. No future survival event is inserted into the compensator; the
future estimate is conditional on the complete actual receiving history.

## FIM5. Actual endpoint matrix lower bound after averaging spatial births

Assume now that the ENTIRE velocity path is independent of X_*. This
holds in the explicit scalar law FIM2, since V_* and L were sampled
independently of X_* and the time change uses neither X_* nor X. It
does NOT require V_* to be independent of its future increment path.

Let X_* have a compact probability density f satisfying

    0<=f<=F_*,
    f(z)>=f_*>0 on [-K-b_0R,K+b_0R],                    (FIM10)

where R is the finite constant in FIM9. Such smooth compact product
sources exist. The plateau width is an explicit assumption; no bound
is asserted for an arbitrary singular spatial birth measure.

Set D_T=integral_0^T V_s ds. Conditional on the actual velocity path,
X_T=X_*+D_T is a translation of the independent spatial birth variable.
The ACTUAL spatial density and Gaussian-weighted moment density are
therefore

    p(T,x)=E[f(x-D_T)],

    M(T,x)=E[f(x-D_T)e^(-V_T^2)
                       (1,V_T) tensor (1,V_T)].           (FIM11)

This identity averages all future paths; it does not freeze a receiver
against an altered path law. In particular p<=F_* globally.

For |x|<=K and on either event FIM9, |D_T|<=b_0R, so f(x-D_T)>=f_*.
Given a vector z=(z_0,z_1), use both disjoint velocity intervals to obtain

    z^T M(T,x) z
      >= f_* c_* e^(-25/16)
           [inf_(v in I_-) (z_0+z_1v)^2
                    +inf_(v in I_+) (z_0+z_1v)^2].        (FIM12)

For any v_- in I_-, v_+ in I_+, their separation is at least 3/2 and
their absolute values are at most 5/4. The two-row Gram matrix has
determinant (v_+-v_-)^2 and trace 2+v_-^2+v_+^2. Thus the bracket in
FIM12 is at least

    kappa_0 |z|^2,
    kappa_0=(3/2)^2/[2+2(5/4)^2]>0.                      (FIM13)

The infima are attained independently on the compact intervals, so
the same two-point estimate applies to the minimizing pair. Consequently

    M(T,x)>=m_* I_2,
    m_*=f_*c_*e^(-25/16)kappa_0,

    A(T,x):=E[e^(-V_T^2)(1,V_T) tensor (1,V_T) | X_T=x]
          =M(T,x)/p(T,x)
          >=(m_*/F_*) I_2                              (FIM14)

for almost every x in (-K,K) and every T in [a_0,b_0]. Also M_00<=p,
so p>=m_* there, and A has the usual universal upper matrix bound.
This is a uniform lower bound relative to the ACTUAL spatial marginal,
on a fixed positive-age open spacetime strip.

A finite mixture of genuine birth times, all of whose observation ages
lie in [a_0,b_0] and whose spatial birth densities satisfy the SAME FIM10,
retains both bounds before dividing by the total mass. No fresh-source
face is moved to an old time. If a bounded positive endpoint ground g
is inserted, the same proof multiplies the numerator lower bound by
min_(|v|<=5/4)g(v) and the denominator upper bound by ||g||_infinity.
It still uses that one original weighted population.

For the unweighted conservative law the actual CAO bounded-test current
interface therefore applies on the open strip and box. Its nondegeneracy
premise is verified for this particular source class, despite the exact
receiver decoding FIM8. If both conserved spatial colors were readable
there and had positive mass, CAO would exclude their mutual singularity.
This last implication uses CAO's already audited external adjoint theorem;
the endpoint inequality FIM14 itself uses only the displayed elementary
calculation and actual-law finite-channel estimate.

## FIM6. The endpoint comparison still needed for arbitrary old sources

For a general native first-product population, neither of the two
spatial-source inputs of FIM11 is currently available:

1. The spatial source may be singular, so its conditional translation
   need not have the bounded density and positive plateau FIM10.
2. The actual row may depend on physical position. Then the velocity
   path generally depends on X_* and the translation disintegration
   in FIM11 is no longer valid with an independent f.

Conditioning instead on the whole future physical increment path does
not repair either point: FIM8 shows that it can collapse the fresh
receiver to a point even for a smooth state row. A two-mark proof must
therefore average the subsequent feedback, rather than assign an
independent fresh receiver along a frozen future path.

One precise sufficient endpoint statement is the following finite-cone
measure domination. For two fixed disjoint compact velocity intervals
I_-,I_+ and one connected open old-source region O, prove on the SAME
actual population that

    P((t,X_t) in B, V_t in I_i)dt
          >=c_i P((t,X_t) in B)dt,     i=-,+,             (FIM15)

for every Borel B contained in O, with c_i>0 independent of the native
index. The Gaussian weight and two-point Gram estimate then give CAO's
matrix lower bound immediately. FIM9 gives positive UNCONDITIONAL cone
mass; FIM15 requires its domination relative to the actual spatial
marginal. That change of quantifier is the precise unpaid endpoint
comparison. It cannot be replaced by positive probabilities of target
balls or by a fixed positive spatial blur.

FIM15 is sufficient and stronger than necessary. The exact minimal
matrix premise is domination, for every constant z in R^2, of the
measure E[e^(-V_t^2)(z_0+z_1V_t)^2; (t,X_t) in dz] by c|z|^2 times
the actual spatial occupation on O. No proof or counterexample of that
minimal premise for arbitrary original rows is supplied here.

## Sources and provenance

- GFE5, `research/2026-11-08-endpoint-communication/notes/common_core_finite_energy_row_overlap.md`,
  blob `742046e5ed1249ac52aeef8bb5bf318dfb2b3a2d`, and its independent
  audit `root_audit_covariant_core_and_finite_action.md`, blob
  `28bda6a4d81b8cf029e704f2a2b560144c15271f`: the inherited smooth
  monotone scalar coefficient and dyadic activity-count path singularity
  mechanism. FIM1--2 retain that mechanism, restore the full tail, and
  derive the random genuine-receiver conditional point-mass consequence.
- OPF v1, `research/2026-11-15-continuation/notes/spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`: specific independent
  inherited-path representation, old-age actual moment bound and direct
  label rigidity. Its independence premise is not imported here.
- CAO, `research/2026-10-28-window/conditional_covariance_adjoint_overlap.md`,
  blob `8239f5ca07a37993f6f6de34bf1954e6c64848a8`; independent audit
  `495398ac3da46fd60e8386845cc7f0a296e8f7a8`: exact OPEN-region conditional
  matrix/current overlap interface, read in full for this continuation.
- AJS v1, blob `c7761ef94efc1f0a1952a82d8d8e441931441966`, and IFC v1,
  blob `5adba58800b2772c59c101b9b80e2585390e0561`: original full-row
  conditional maximal estimate and incoming selected-mark compensation.
- CMR, `research/2026-10-30-second-window/geometry_compact_matrix_reaction_and_determinant_rectangle.md`,
  blob `98a37464a1c94c05ebc4c17f92fbea8885248533`, and PMR, blob
  `4dcef68acd1b0451c632e298d8b8a335a5ebec52`: the older full-row positive
  matrix reaction is already available. It does not by itself imply
  the conditional endpoint domination FIM15.

The current additions are the receiver-posterior corollary with its
actual full-tail construction and the endpoint comparison FIM14 for
the explicitly independent spatial-source class. No unrestricted
conditional matrix lower bound, native contradiction, or target Holder
estimate is claimed.
