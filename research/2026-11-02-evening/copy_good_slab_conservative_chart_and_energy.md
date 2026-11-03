# The good first-source slab retains a raw chart and the original energy

Date: 2026-11-03. Author: /root/copy_current.
The simultaneous square-error selection was suggested independently by
/root. Status: auxiliary theorem; independent audit requested.
The actual endpoint/pressure overlap and born-subcurrent identification
remain separate obligations.

## GSC1. One selected slab for absolute AND squared original errors

Use GSL's original marked law on [a,b], its immutable initial labels
I=i, i=0,1, and one genuine even annular source j_A of rate lambda>0.
Assume the original M is a square-integrable martingale. Put

    R_t^(1)=|M_t-I|,       R_t^(2)=(M_t-I)^2,
    Delta=sum_(i=0,1) E_P[R_b^(1)+R_b^(2) | I=i].

Both errors are original nonnegative integrable submartingales. Apply
GSL's disjoint first-source selection to their SUM. The same proof
gives a deterministic common slab [s,T], T-s=ell h, and actual laws
Q_i with

    dQ_i/dP_i=exp[(tau-s)/h]1_(s<tau<=T)/z,
    P_i=P(.|I=i),
    z=int_s^T exp[(r-s)/h]lambda exp[-lambda(r-a)]dr,

such that

    sum_i E_Qi[R_T^(1)+R_T^(2)]<=C_0 Delta,
    C_0=e^ell/[1-exp(-lambda(b-a)/2)].                 (GSC1)

Here tau is the ORIGINAL first source after a. The usual GSL lower
bound on the total length of the partition is retained. The same
slab serves both errors and both labels. In the sharp-family use one
must have the stated ORIGINAL endpoint square budget as well as its
L1 budget; this note does not manufacture the former from the latter.

For the phase/energy assertions below take the selected EOS scope of
LMT: K(t,z,w) is the original deterministic feedback row, and

    M_t=U(t,Z_t)-int_a^t f(r,Z_r)dr

for the actual classical profile and its paid original source f.
Thus Delta M at a physical mark w is Delta_w U. If f=0 this is simply
the original profile martingale. Under merely predictable original
controls the corresponding pathwise retained row must be kept; one
must not silently identify different state projections.

## GSC2. Uniform ORIGINAL fidelity at every actual stopping time

Fix i and work relative to P_i. On the event t<tau, s<=t<=T, the
density process of Q_i is exactly

    Z_t^Q=exp[lambda(t-a)] S_h(t),
    S_h(t)=int_t^T exp[(r-s)/h]lambda exp[-lambda(r-a)]dr/z.
                                                               (GSC2)

In particular 0<=Z_t^Q<=exp[lambda(b-a)] there. On t>=tau the terminal
likelihood is already known and equals exp[(tau-s)/h]1_(s<tau<=T)/z.
The same identities hold at bounded stopping times by the density
martingale and the deterministic source-clock conditional law.

Let theta be any common-filtration stopping time with s<=theta<=T.
For k=1,2, split {theta<tau} and {theta>=tau}. On the first part use
the bounded prebirth density and original optional submartingality:

    E_Qi[R_theta^(k);theta<tau]
       <=exp[lambda(b-a)] E_Pi R_b^(k).

On the second part the terminal likelihood is F_theta-measurable.
The ORIGINAL conditional inequality R_theta^(k)<=E[R_T^(k)|F_theta]
therefore gives

    E_Qi[R_theta^(k);theta>=tau]<=E_Qi R_T^(k).

Combining with GSC1 proves, uniformly in h,

    sum_i E_Qi R_(theta_i)^(k)<=C Delta,       k=1,2,    (GSC3)

even for separately chosen common-filtration stopping times theta_i.
No assertion that M itself is a Q martingale was used.

This also pays actual capped clocks. If A is an adapted nondecreasing
cadlag clock on the selected slab, A_s=0 and A_T<=K_*, inverse-level
sampling at its actual stopping times gives

    E_Qi int_(s,T] R_t^(k) dA_t<=C K_* Delta.           (GSC4)

At a clock atom all its levels sample the TRUE postvalue R_t.
The reached flag is retained. One first proves the statement for the
common raw filtration or its compatible completion, and then exhausts
the usual bounded stopping localizations. No new-law Palm mean or
exceptional ordinary-time value is substituted for that postvalue.

If the original profile has nonzero source f, these are first statements
for its compensated martingale M. For ||f||_infinity<=epsilon_f on
[a,b], the ACTUAL U postvalue version follows with the explicit added
cost K_*(b-a)epsilon_f for absolute error, and with
2C K_* Delta+2K_*(b-a)^2 epsilon_f^2 for squared error. The source
compensation is therefore retained rather than silently omitted.

In particular first-exit stopping of the original fidelity gives the
usual O(Delta/epsilon) absolute-error exit probability, uniformly in h.
The complete exit face remains part of the stopped experiment.

## GSC3. The predictable prevalue and the distinguished jump are paid

Original first-source compensation gives, for k=1,2,

    E_Qi R_(tau-)^(k)
      =(lambda/z) int_s^T exp[(r-s)/h]
                       E_Pi[1_(tau>=r)R_(r-)^(k)]dr
      <=C E_Pi R_b^(k).                               (GSC5)

Indeed z>=lambda exp[-lambda(b-a)] ell h, whereas the unweighted
exponential integral is h(e^ell-1). Constants are independent of h.
The postvalue is paid by GSL optional conditioning at the actual tau
and GSC1. Consequently

    sum_i E_Qi |Delta M_tau|<=C Delta,
    sum_i E_Qi |Delta M_tau|^2<=C Delta,                (GSC6)

using |Delta M|<=R_tau^(1)+R_tau-^(1) and
|Delta M|^2<=2R_tau^(2)+2R_tau-^(2). These estimates concern the same
original marked source and its original postfuture.

## GSC4. Exact augmented row and conservative phase equations

Write d=c-lambda, c=1/h. For d!=0 the forced first-source density and
survival function in physical time are

    f_h(t)=d exp[d(t-s)]/(exp[d ell h]-1),
    S_h(t)=[exp[d ell h]-exp[d(t-s)]]/(exp[d ell h]-1).

Their continuous d=0 limits are understood. The hazard is

    q_h(t)=f_h(t)/S_h(t)
          =d/(exp[d(T-t)]-1).                          (GSC7)

Before the distinguished first source the unselected row is K-j_A;
the forced event has mark law j_A nu/lambda and hazard q_h. After it
the whole original row resumes. Thus in the actual flagged filtration
the row is

    K_i^Q(t,omega,w)
       =K(t,Z_pre,w)
          +(q_h(t)/lambda-1)1_(t<tau)j_A(w).           (GSC8)

It is even. K-j_A keeps the stated positive lower floor if the channel
was chosen below half the original floor, as allowed in GSL1.
For sufficiently small h depending only on lambda and ell,

    q_h(t)>=lambda,        s<=t<T,
    f_h(t)<=C_ell/h.                                   (GSC9)

For example take c>=2lambda max(1,e^ell-1); then
d>=c/2 and q_h(s)>=c/[2(e^ell-1)]. In this range GSC8 is a
NONNEGATIVE addition to the original row, on its same finite annulus.
The hazard diverges at T, but there is exactly one distinguished event
and q_h(t)S_h(t)=f_h(t). No bounded terminal hazard is asserted.

Let nu_i,t=Law_Qi(Z_t) and nu_i,t^0=Law_Qi(Z_t,t<tau). Then
nu_i,t^0 has mass S_h(t) and is a submeasure of nu_i,t. Define

    J_A^* eta=int eta(dx,dv)j_A(w)nu(dw)delta_(x,v+w)
                                             -lambda eta.

The exact phase equation, retaining the ORIGINAL K, is

    (partial_t+v partial_x)nu_i
       =L_K^*nu_i+Q_i,
    Q_i(dt,dz)=(q_h/lambda-1)J_A^*nu_i,t^0(dz)dt.       (GSC10)

Both local base mass and first-momentum projections of Q_i are zero.
The latter uses precisely the even source's zero first mark moment.
Thus nu_i has conservative mass and momentum equations. Its true
initial law is the survival-biased left edge from GSL9; its true
terminal law is the selected first-source cohort, not the PCT terminal
age law. These two faces are never replaced by old ordinary marginals.

The phase source satisfies

    |Q_i|(dt x phase)<=2(f_h(t)+lambda S_h(t))dt,
    |Q_i|([s,T] x phase)<=2(1+lambda ell h).            (GSC11)

For compact C^2 eta, the ENTIRE entropy source includes both
int L_K eta dnu_i and int eta dQ_i. Its cumulative spatial source
has magnitude at most C_eta(1+h^-1), and integrated time mass O_eta(1).

## GSC5. The full new-law quadratic energy is O(Delta)

The classical profile Ito formula under the actual row GSC8 gives

    M_t=M_s+M_t^Q+A_t,
    dA_t=b_t dt,
    b_t=(q_h/lambda-1)1_(t<tau)
                            int j_A(w)Delta_w U(t,Z_pre)nu(dw),  (GSC12)

where M^Q is a Q-local martingale starting at zero. Original source f
has already been subtracted in M. Source compensation in the NEW
flagged law, together with GSC6 and q_h>=lambda, yields

    E_Qi TV(A;[s,T])<=E_Qi |Delta M_tau|<=C Delta.       (GSC13)

There is also the stronger, exactly needed cross-term estimate

    E_Qi int_s^T |M_(t-)-i| |b_t|dt
       <=E_Qi[|M_(tau-)-i| |Delta M_tau|]
       <=(E_Qi R_(tau-)^(2) E_Qi |Delta M_tau|^2)^(1/2)
       <=C Delta.                                     (GSC14)

Only the same distinguished source has been compensated. No future
maximum or error is inserted as a predictable integrand.

Apply the Q Ito formula to (M-i)^2 at bounded localizing stops.
The actual initial square is retained with its negative sign, GSC3
pays each stopped terminal square, and GSC14 pays the drift cross term.
Fatou then gives

    E_Qi [M^Q]_T<=C Delta.                             (GSC15)

The bracket is consequently integrable. At each fixed h the terminal
likelihood defining Q_i is bounded by e^ell/z, so the original
class-D square family transfers its needed uniform integrability;
the integrable drift cross term permits the usual removal of these
localizations. The exact equality with both true faces is

    E_Qi R_T^(2)-E_Qi R_s^(2)
       =E_Qi [M^Q]_T
                    +2E_Qi int_s^T (M_(t-)-i)b_t dt.    (GSC16)

For the pure-jump kinetic profile the bracket is the actual sum of
(Delta_w U)^2. Its NEW-law compensator gives, in particular,

    E_Qi int_s^T int K_i^Q(t,omega,w)
                             |Delta_w U|^2 nu(dw)dt<=C Delta.     (GSC17)

This includes the whole ORIGINAL row and the added distinguished row.
Since the added part is nonnegative in GSC9, each of those two energy
parts is also bounded by C Delta separately. If an additional
continuous martingale part were present, its nonnegative bracket is
retained in GSC15 rather than subtracted.

Thus a genuinely paid original endpoint square budget O(alpha)
survives this selected first-source tilt as FULL Q quadratic energy
O(alpha), with no inverse-h factor. The new source-induced drift has
total variation O(alpha), rather than being silently set to zero.

## GSC6. Raw own-chart and stretched-interior consequences

In LMT/RCC's bounded-jump, finite-moment scope, the survival-biased
left law has uniformly bounded stated moments. Removing the one
distinguished bounded source jump leaves an actual Q martingale with
the original bounded-jump bracket and higher-jump moment rates.
Hence nu_i has uniformly bounded second (and available higher)
velocity moments and first position moments on the h slab. Its phase
law is narrowly continuous, and first velocity moments are uniformly
integrable. Nonatomic spatial marginals transfer from the original
law by absolute continuity of Q_i with respect to P.

Conservative moments, GSC10--11, and the compact entropy-source bound
verify ALL RCC hypotheses with the original K plus finite Q_i.
Therefore the entire selected slab has a raw conservative convex
moment chart, compact-entropy Lipschitz chains with constants O(1+h^-1),
and a finite ORIGINAL-row normal threshold-current lift with positive
vertical hinge flux. RCC retains the true survival-biased initial
face and the true first-source terminal face. No uniform terminal
bound for the enhanced row is needed by that formulation.

For a smooth physical time cutoff supported in a fixed relative
interior, T-t>=delta h, one additionally has q_h<=C_delta/h and
nu_i^0<=nu_i. Thus the projected variation of Q_i is at most
C_delta h^-1 times the actual base law there. HST's stretched-chart
uniform H1 and localized whole-work argument applies with all of its
signed time-cutoff and threshold faces retained. This interior bound
is not asserted for the sharp terminal face.

These constructions can be applied separately to each label or to
their fixed convex mixture, which has the same whole ordinary velocity
graph. They do not identify the corresponding born-only or immutable-
label current as a normal positive subcurrent. No overlap of the two
survival-biased launch laws, nor a Borel hitting contraction, has been
deduced merely from GSC3, GSC17 or raw-current normality.

## Sources and exact continuation

- GSL, `trace_first_source_good_slab_fidelity.md`,
  `c31c759024c320ff67c7a42f009d2b4d97ddd1c7`; independent receipt
  `copy_audit_first_source_good_slab.md`,
  `0bdd607c0ce4b98fa41161588e0cdc2b4c76de26`.
- RCC, `root_raw_conservative_compact_entropy_lift.md`: original-row
  plus finite-source raw-chart theorem, with full endpoint retention.
- HST, `trace_short_slab_stretched_entropy_h1.md`: the specifically
  localized uniform H1/whole-work theorem, not a sharp-endpoint claim.
- The optional source postvalue and cap principle is inherited from
  SCT/FCT. GSC2--5 verify it, the extra drift, and the FULL quadratic
  energy for this NEW selected law from its original fidelity budgets.

The next substantive obligation is an actual overlap/current estimate
using this now-paid original profile on the selected law. It must keep
the source, the true launch/end faces, and the current in one chart;
generic domination of a tagged phase law does not supply that step.
