# A positive linear-age martingale tilt and a conservative whole-graph chart

Date: 2026-11-03. Author: /root/entropy_gate.
The enhanced-row and path-martingale identities were independently
reconstructed by /root and /root/copy_current during their derivation.
Status: auxiliary theorem; independent audit requested.
No identification of a born-only current with a positive subcurrent of
the full chart current is asserted.

## LMT1. One actual law and a short slab

Use the same original selected scalar bounded-jump whole-graph law P
as RTP/FAT. Write Z=(X,V), X'=V, mu_t=Law_P(Z_t). The actual physical
row is increment-even K, with the retained original stable lower floor
and upper bound. The genuine annular source has deterministic even
mark intensity j_A(w)nu(dw), rate lambda_0>0, and bounded marks. Thus

    integral j_A nu=lambda_0,     integral w j_A nu=0.

Zero first mark moment suffices for the moment calculations, while
evenness is retained for the new-row assertions. Assume the usual
bounded-jump finite-moment scope of PPA/USP, including finite first
position moment and E_P sup_(0<=t<=T)|V_t|^6<infinity.
Keep its buffered strip and EVERY-time nonatomic spatial marginals
as in PPA1; FTC/PTC supplies this property in the original actual-law
scope. Absolute continuity of the tilted law below preserves it at
each deterministic time.

Let N count this ACTUAL source and let

    T_h(t)=c integral_(0,t]exp[-c(t-r)]dN_r,  c=1/h,
    a_h(t,z)=E_P[T_h(t)|Z_t=z].

The standard zero-age start is used for the explicit mass formula;
the construction also works with an integrable nonnegative age already
present at the left endpoint. Fix a slab

    s<=t<=b=s+ell/c<=T,
    kappa(t)=exp[c(t-s)],
    C>=1+lambda_0 exp(ell),
    D(t)=C-lambda_0 kappa(t)>=1.                         (LMT1)

Here ell and C are fixed independently of h. Use admissible endpoint
versions or retain the actual one-sided endpoint laws.

## LMT2. The pathwise positive martingale

Define the ACTUAL history variable and its ordinary phase projection

    L_t=D(t)+kappa(t)T_h(t),
    B(t,z)=D(t)+kappa(t)a_h(t,z)=E_P[L_t|Z_t=z].           (LMT2)

Both are at least one. The pathwise age equation gives

    dL_t=c kappa(t)(dN_t-lambda_0 dt),
    L_b=T_h(s)+D(b)+c sum_(s<tau<=b, source) kappa(tau).   (LMT3)

The deterministic integrand is bounded on this fixed slab, and N has
its original constant-rate compensator. Thus L is a genuine positive
square-integrable P-martingale on [s,b]. There is no reverse projection
or future conditioning in this assertion.

Its constant expectation is

    M_0=E_P L_t=C+E_P T_h(s)-lambda_0.

For the zero-age start E T_h(s)=lambda_0(1-exp[-cs]), so

    M_0=C-lambda_0 exp[-cs],      1<=M_0<=C.             (LMT4)

Define a probability Q on the original path history through b by

    dQ/dP=L_b/M_0.

Then its density on F_t, s<=t<=b, is L_t/M_0, and its exact phase law is

    Law_Q(Z_t)=B(t,z)mu_t(dz)/M_0.                      (LMT5)

In particular Q and P are mutually absolutely continuous on this finite
history sigma-field. The whole ordinary graph is unchanged. This is an
ACTUAL path law with the specified weighted marginals, not an inference
from a formal forward equation or an unverified superposition theorem.

## LMT3. Its actual enhanced even row and its state projection

At a physical jump L increases by c kappa exactly when the actual
source coin is accepted, and otherwise does not jump. For a bounded
predictable marked test, use optional conditioning of L_b at the actual
jump, then the ORIGINAL marked compensator. The resulting Q row is

    K_Q(t,omega,w)=K(t,Z_(t-),w)
                         +[c kappa(t)/L_(t-)]j_A(w).    (LMT6)

This is a predictable HISTORY-dependent even row. Its added part is
nonnegative, has the same fixed annular support, and has total rate
at most c kappa lambda_0. Consequently

    integral_s^b added_rate dt
                         <=lambda_0(exp(ell)-1).        (LMT7)

All original marks and the original small-mark lower floor remain.
For each fixed h the upper row constant is finite; it may grow like c.
No uniform-in-h upper ellipticity constant is claimed.

At ordinary phase points the Q conditional expectation of 1/L is 1/B:
indeed the Q phase-conditioning weights the P law by L. Thus the
state-projected intensity is exactly

    K_bar_Q(t,z,w)=K(t,z,w)+[c kappa(t)/B(t,z)]j_A(w).    (LMT8)

Equation LMT8 is a conditional intensity projection. It does not by
itself say the actual Q process is Markov with that row.

One may independently color each original source jump under Q as an
extra jump with probability c kappa/(L_pre+c kappa). Its compensated
birth measure, with the original pre/post physical marks retained, is

    M_0^(-1)c kappa(t) beta_source^P(dt,dz_pre,dw).        (LMT9)

The complementary source marks have the original source intensity;
all other original marks likewise retain their original intensity.
These independent extra labels can occur more than once. Their future
is the Q future. The DIFFERENT one-distinguished-source representation
in LMT6 below has original P future after its marked birth.

## LMT4. Exact full phase and moment conservation

Let W_t=B(t,.)mu_t, an unnormalized positive measure. The linear age
equation and kappa'=c kappa give exactly

    (partial_t+v partial_x)W
       =L_K^* W+c kappa(t)[beta_source,post^P
                                      -lambda_0 mu_t dt]. (LMT10)

The additional source is also a genuine conservative jump operator:

    c kappa[beta_source,post^P-lambda_0 mu dt]
                           =L_((c kappa/B)j_A)^* W.      (LMT11)

Thus LMT10 is the conservative forward equation for LMT8. Its phase
source, when the ORIGINAL row K is retained separately, is signed and
has zero base mass and zero base momentum. The latter uses precisely
the zero first source-mark moment. If

    rho_W=integral W(dv),
    j_W=integral v W(dv),
    P_W=integral v^2 W(dv),

then distributionally on the slab

    partial_t rho_W+partial_x j_W=0,
    partial_t j_W+partial_x P_W=0.                       (LMT12)

Equivalently W=kappa(a_h mu-lambda_0 mu)+C mu: the same integrating
factor cancels both base equations. The original age and the ordinary
velocity graph have not been changed.

## LMT5. Uniform moments, the raw convex chart, and compact entropies

The new law has finite required velocity and position moments at every
fixed h. More usefully, they can be bounded uniformly on these slabs.
For example, expand T_h(t) through the TRUE source count. Conditional
future bounded-jump estimates after an actual source tau give

    E_P[sup_(r<=T)|V_r|^p | F_tau]
       <=C_(p,T)[1+sup_(r<=tau)|V_r|^p],

for p<=6 in the stated initial-moment scope. At the source the bounded
mark changes the past maximum by at most a fixed constant in this
bound. Compensating the predictable pre-source maximum therefore gives

    E_P[T_h(t) sup_(r<=T)|V_r|^p]
       <=C_(p,T,source)[1+E_P sup_(r<=T)|V_r|^p],          (LMT13)

with no power of c. To justify conditioning when the displayed final
maximum extends past t, enumerate the true source stops and apply the
conditional estimate at each stop before compensating. The exponential
weights have c integral_0^t exp[-c(t-r)]dr<=1. No future-good event is
inserted into a compensator. The analogous conditional position bound
uses |X_tau|+T|V_tau| and finite E_P sup|X|, yielding the same conclusion
for the first position moment. LMT2 and kappa<=exp(ell) then pay these
moments for Q, uniformly in h on the stated finite horizon.

Ordinary Holder with E T_h^2 would unnecessarily lose a power of c;
LMT13 uses the original actual source chronology instead.

Define the raw hinge

    H_W(t,x)=integral (x-y)_+ rho_W(t,dy).

The retained first position moment makes it finite. LMT12 gives

    D^2_(t,x) H_W = [[P_W,-j_W],[-j_W,rho_W]] >=0.        (LMT14)

This is the standard distributional moment computation, retaining the
true slab endpoint laws. Thus the raw physical Minty chart of H_W is
convex. It needs NO cemetery law and NO time-stretch correction. The
mass M_0 and first velocity moment bound its gradient on the slab,
uniformly in h with ell fixed. The original whole graph, rather than a
completed multi-velocity graph, is its ordinary population.

For a compact smooth velocity test eta the exact entropy source is

    s_eta(dt,dx)
       =integral B L_K eta dmu_t dt
          +c kappa integral j_A(w)[eta(v+w)-eta(v)]
                                                   dmu_t nu(dw)dt. (LMT15)

The first term must not be omitted. The stable upper row bound for
bounded C^2 tests, the fixed mass M_0 and the finite source rate give

    |s_eta|(dt x R)<=C_eta M_0 dt
                         +2c exp(ell)lambda_0||eta||_infinity dt.
                                                               (LMT16)

Hence its cumulative spatial source G_eta is bounded by C_eta(1+c).
This is a genuine time density, not a singular time measure.

At a common positive observation scale, compact entropy derivatives
in this RAW chart have the same adjugate formulas as OCC3 with beta=0.
The two pair numerators are bounded by C_eta times
rho_W P_W-j_W^2, using the two compact Lipschitz functions eta(v) and
v eta(v). The latter is globally Lipschitz because eta is compact.
The G_eta terms are bounded by (1+|G_eta|), since
(1+rho_W)/J<=1 and |j_W|/J<=1/2 for
J=1+rho_W+P_W+rho_W P_W-j_W^2. Therefore the compact entropy potential
composed with the inverse raw chart is locally Lipschitz, with a bound
C_eta(1+c) at fixed h. This argument requires no velocity-support
bound; the compactness of eta and the paid moment bounds suffice.

The actual conservative Q law also lies in the bounded-jump finite-
moment whole-graph scope of the original PPA/MEC/TNC constructions,
with its actual predictable row LMT6 and fixed-h row constants. Its
full threshold current uses the enhanced row and has positive hinge
generator. If the original K is retained instead, its vertical
component is still positive and the signed boundary is precisely
LMT10. This original-row current equals the enhanced-row current minus
the explicitly finite pure vertical extra-row current. Thus it is a
finite normal own-chart current after the usual compact localization,
with every endpoint face retained. Subtracting that vertical current
does not assert a mass-additive positive-subcurrent relation.

Here are two exact normalization and normality details. The raw hinge
for W is M_0 times that for the probability law Q. Their graph-Minty
coordinates have the explicit transition

    y_W=M_0 y_Q+(1-M_0)G_Q(y_Q),
    y_Q=M_0^(-1)y_W+(1-M_0^(-1))G_W(y_W),

where G_Q,G_W are the convex resolvents. Both maps are Lipschitz, with
constants depending only on the fixed positive M_0. This scalar
normalization is not the arbitrary weighted chart transfer excluded by
WCO.

Before its base-only chart push, the extra vertical current is

    V_extra=-(0,0, c kappa(t) L_jA eta_a(v))
                                             mu_t(dz)dt da,
    eta_a(v)=(a-v)_+.

Its total mass in threshold is paid by
integral_R L_jA eta_a(v)da=(1/2)integral w^2 j_A(w)nu(dw).
Its threshold derivative is a finite signed measure, with total
variation bounded by integral |w|j_A(w)nu(dw), because
integral_R |1_(v+w<a)-1_(v<a)|da=|w|. Multiplication by c kappa and
integration over the slab leave finite O(1) bounds. A common base-only
chart push preserves vertical mass and commutes with differentiation
in a. Thus this is a NORMAL pure vertical current, not merely a finite
vector measure; its subtraction above keeps the exact marked phase
boundary. Ordinary compact faces are retained as usual.

The integrated phase-source variation from the added row is at most

    2lambda_0(exp(ell)-1),                              (LMT17)

and the compact source budget LMT16 integrates to O_eta(1) on the
ell/c slab. Compact entropy Lipschitz constants may still grow like c.
No claim of uniform Lipschitz constants or inter-chart transition is
made.

## LMT6. One distinguished ORIGINAL source, with its original future

The positive terminal decomposition LMT3 defines a joint finite measure
on original paths and a born/unborn flag. Give an ALREADY BORN initial
mark the weight

    T_h(s) P(domega)/M_0,

an unborn-through-b mark the weight D(b)P(domega)/M_0, and give a
new distinguished-source mark tau in (s,b] the joint measure

    M_0^(-1)c kappa(tau) P(domega)
           summed over the ACTUAL original source events tau.    (LMT18)

Their sum is exactly Q. The distinguished source's physical pre/post
birth marginal is LMT9. On its newly born branch the weighting depends
only on the history through the actual source tau. Consequently the
conditional future after tau is EXACTLY the original P conditional
future. The already born initial branch similarly has the original
future after s. EOS/SCF identifies the original selected phase kernel
on these actual supports when that state-kernel formulation is needed.
No off-support forced source and no replacement continuation occur.

For clarity, the distinguished mark is not declared to be a stopping
time in the old P filtration. In the augmented law reveal the born
flag at s or at its distinguished occurrence. The unborn past marginal
at time t, as a measure on F_t, is exactly

    Q(domega|F_t, flag=0) in unnormalized form
                              =D(t)P(domega|F_t)/M_0.     (LMT19)

Indeed the conditional expected total weight of FUTURE original source
marks is c lambda_0 integral_t^b kappa(r)dr
=lambda_0[kappa(b)-kappa(t)]. This plus D(b) is D(t).
The already born initial branch is deliberately NOT included in this
unborn population. Direct compensation of the joint law consequently
gives the following honest dynamics in the augmented flag filtration:

    flag=0: original physical row K, plus distinguished jump row
                              [c kappa(t)/D(t)]j_A(w);
    at that jump: flag changes from 0 to 1;
    flag=1: original physical row K and original P future.          (LMT20)

Here D(t)>=1, and the additional distinguished rate is the deterministic
quantity lambda_0 c kappa(t)/D(t). The initial unborn phase population is
D(s)mu_s/M_0. Its survival fraction is D(t)/D(s), since
D'=-lambda_0 c kappa. The initial born phase population is
T_h(s)-weighted mu_s/M_0. At every later time the exact flag marginals
are

    unborn: D(t)mu_t/M_0,
    born:   kappa(t)a_h(t,.)mu_t/M_0.                    (LMT21)

For the untagged physical jumps while flag=0, the surviving density
D(t) has no jump at their occurrence, so their row is K. The marked
jump compensation cancels D(t) and gives LMT18. After the mark its
path-density contribution is the past-measurable constant c kappa(tau),
so the original future remains. These calculations verify the
martingale and compensator assertions without a globally defined
forced-jump transition kernel. They also show directly that this is
an actual source-cohort coupling, with a stopping-time mark in its
OWN augmented filtration.

The distinguished flag occurs at most once after s. It is different
from the independent extra coloring in LMT3, despite having the same
expected birth measure. Its enhanced BEFORE-birth row and its original
AFTER-birth row are both even, preserve the original small marks, and
have the deterministic integrated additional-rate bound LMT7. The
unmarked path marginal is exactly Q. Filtering out the flag and using
only the original full history gives LMT6; projecting further to one
ordinary phase gives LMT8. Neither projection is declared to equal
conditioning on the entire phase past.

For comparison, if the initial T_h(s) branch is instead placed in the
unborn background, the denominator in LMT20 is T_h(s)+D(t) and the new
born marginal omits that initial cohort. This alternative convention
has the same Q path marginal, but LMT19--21 use the cleaner convention
with the initial age ALREADY born, suggested independently by /root.

## LMT7. What this pays, and the remaining current interface

This construction supplies simultaneously:

- an actual positive auxiliary law with exactly B mu/M_0 marginals;
- a conservative raw whole-graph convex chart with no cemetery;
- a genuine finite-rate distinguished source with the original source
  birth measure and the ORIGINAL post-source future;
- finite fixed-h compact entropy chains and exact retained source/face
  terms, with O(1) integrated data on a length-O(h) slab.

The current of the born-only tagged subpopulation is a different
object from the total threshold current. Dominating its phase measure
by B mu does not automatically dominate its lifted current as a
mass-additive positive subcurrent. In a synchronized pair expansion,
an endpoint tag on only one factor leaves the mixed tag-difference term;
the symmetric B B' pressure cancellation of the full law does not pay
that term by itself. This is the exact interface that must still be
proved before identifying a Smirnov cohort with the original source
future. LMT18--20 pay the probability-law coupling, not that geometric
current restriction.

The nonlinear logarithmic entropy current is not substituted by the
linear law above. Its additive-constant source gate, and the original
unrestricted Holder problem, remain unresolved.

## Dependencies and provenance

- RTP/FAT: the same actual source age, selected original marked-future
  law, and source-support chronology.
- FPE: the exact linear phase equation, also obtainable directly from
  the original actual source tag and the forward product rule.
- PPA/MEC/TNC: bounded-jump finite-moment whole-graph chart and full
  threshold-current results, now applied to the ACTUAL Q law in their
  explicit fixed-h scope.
- OCC: the direct compact-entropy adjugate calculation. Here bounded
  time-density G_eta removes the need for OCC's source-time stretch.
- MBC: marked boundary selection remains distinct from the tagged
  original-future law supplied here.

The positive martingale tilt, its conservative moment cancellation,
and the distinguished-source representation are elementary same-law
identities derived above. They do not use a new density theorem,
detailed balance, a global source-Palm kernel, or a speculative
superposition principle.
