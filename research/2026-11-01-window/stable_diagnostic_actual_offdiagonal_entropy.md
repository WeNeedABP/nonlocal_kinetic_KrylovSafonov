# Actual adapted Palm paths have a bounded sufficiently off-diagonal entropy

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: written proof; independent audit requested. This is a positive
future-observation result for unrestricted admitted adapted rows after
the inherited upper-q cutoff. It is not an exact-position or zero-lag
entropy estimate and does not resolve the target.

## AOE1. The actual law and the independent observation

Use the causal A/non-A construction of RDG/APG after the fixed upper-q
cutoff. A events have finite constant rate kappa and actual even marks
with a uniform second-moment bound A_2. The remaining actual velocity
increments are centered and have predictable quadratic-variation trace
rate bounded by C_2. These properties hold uniformly over the admitted
predictable rows: bounded Gaussian tilt and Q/q comparability give a
mark second moment at most Cq, and int_0^qmax q nu(dq)<infinity.
The finite A part may be included in C_2 after the forced event.

No moment of the initial law and no continuity of the row is assumed.
The argument only uses actual conditional future laws, retaining their
adapted rows after insertion; it does not translate a reference path.

At physical time s, average all past clocks and retain only an
independent future non-A clock label omega on (s,s+ell]. Observe the
physical endpoint through an independent full-phase Gaussian of
covariance Sigma_ell(omega)>0 and an independent rational velocity
noise p_R. Additional common spatial blur is permitted. The interval
(s,s+ell] must lie in the available independent clock horizon.
Equivalently, extend only this auxiliary Poisson observation clock
independently beyond the physical horizon; no continuation of the
physical state or PDE is needed for that extension. Assume

    E_omega ||(Sigma_ell^(-1))_xx||<=C_T ell^(-p),
    p=2+1/alpha,  0<ell<=T,  0<alpha<1.                (AOE1)

This is the inverse Schur block, not (Sigma_xx)^(-1). STE2 proves
AOE1 for the lower-active isotropic Gaussian clock. A directional
clock may be used when its angular full-phase inverse-Gram estimate
has separately established AOE1. A fixed common positive temperature
is absorbed into the constant. A finite lower-q truncation alone does
not satisfy AOE1 uniformly, because it can have no future atom.

Let m_(s,ell)^omega and n_(h,s,ell)^omega be the resulting physical
old/recent measures with weights G_s and Z_h(s). They are precisely
the physical-weight pair used in PWT, not terminal Doob weights.
Their regularized entropy is

    F_psi(s,s+ell)=E_omega int m psi(n/m),
    psi(r)=(1+r)log(1+r)-r.

Then, uniformly over h in (0,1], spatial blur, and admitted rows,

    F_psi(s,s+ell)<=C_(R,T)+C_T h^2 ell^(-p),
                      0<s<=T, 0<ell<=T.             (AOE2)

In particular ell(h)=h^(2/p)=h^(2alpha/(2alpha+1)) makes this
entropy uniformly bounded. This lag is much larger than h as h->0.

## AOE2. Coupling actual ordinary and forced-A futures

For Lebesgue-almost every candidate birth time b=s-a, the A-Palm
endpoint law is obtained
by sampling the actual pre-b history, inserting one actual A mark W
with its permitted row, then using the actual conditional future law.
The ordinary endpoint law has the same pre-b history and its ordinary
conditional future. Couple these two continuations conditionally
independently after b. The inserted mark may change every future row;
the proof imposes no agreement of subsequent marks or kernels.

The two velocities share their pre-b value, and their difference at
age u in [0,a] is

    Delta V_u=W+M_u^+-M_u^-,

where the two future martingale increments have uniformly bounded
quadratic variation. Their absolute initial velocities need not have
finite moments. The uniform conditional bound and martingale mean
zero give, with a structural C,

    E|Delta V_a|^2<=C(A_2+C_2 a),
    E|Delta X_a|^2<=C(A_2 a^2+C_2 a^3).                (AOE3)

For example, the second inequality follows from
Delta X_a=aW+int_0^a(M_u^+-M_u^-)du, the vanishing cross term with
W, and Cauchy--Schwarz in u. These estimates compare genuine actual
endpoint laws; the displacement is random and may depend on the
entire two future histories. For a<=T they simplify to

    E|Delta V_a|<=C_T,     E|Delta X_a|^2<=C_T a^2.     (AOE4)

The Palm construction and the ordinary continuation must be the
causal actual conditional laws supplied by APG/RDG. A different
solution chosen after insertion is not permitted. Bounded predictable
bracket estimates apply to both actual conditional futures. One way
to justify the a.e. birth-time versions is to enumerate the actual
A stopping times, apply optional conditional martingale/isometry
bounds after each event, and then disintegrate the Campbell measure
in db. This retains the actual Palm future; deterministic clock
compensator by itself is not an authorization to choose a different
post-insertion solution. Exceptional birth-time null sets do not
affect the exponential age mixture below.

## AOE3. A Gaussian/rational transport-entropy comparison

For any coupling (Y,Y') of two phase laws, independent of omega,
the observed laws P^omega,Q^omega obey

    KL(Q^omega||P^omega)
      <=(1/2)E[(Delta X)^T(Sigma_ell^(-1))_xx Delta X]
                       +L_R E|Delta V|,             (AOE5)
    L_R=(d+3)/(2R).

Indeed retain the entire coupling as a common latent variable.
Translate the Gaussian by (Delta X,0) and the rational noise by
Delta V. Their relative entropies add. Forgetting the coupling and
the split noises is data processing. The rational term follows from
the bounded score |grad log p_R|<=L_R. There is no assumption that
the physical dynamics itself contains an independent Gaussian.

The random physical coupling is independent of the retained future
clock, since all its physical history ends at s. Averaging AOE5,
using AOE1 and AOE4, therefore gives for the age-a actual Palm law

    E_omega KL(Q_a^omega||P^omega)
                          <=C_(R,T)+C_T a^2 ell^(-p). (AOE6)

## AOE4. Accepted births and the exponential age mixture

Define the actual exponentially weighted A count as in APG:

    C_h(s)=sum_(A b<=s) exp(-(s-b)/h),
    a_h(s)=kappa h(1-exp(-s/h)).

Its normalized endpoint law Q_h is the actual A-Palm mixture with
age density exp(-a/h)/[h(1-exp(-s/h))], 0<a<s. After the common
observation and for each future label, the true accepted measures
satisfy

    m>=P,   n<=c_h(s)Q_h,
    c_h(s)=(kappa/2)(1-exp(-s/h)).                     (AOE7)

This uses the actual bound on accepted birth weights b<=1/2;
acceptance may depend on the full endpoint history. Convexity of
relative entropy in Q and AOE6 imply

    c_h E_omega KL(Q_h^omega||P^omega)
                         <=C_(R,T)+C_T h^2 ell^(-p),  (AOE8)

because c_h E_age[a^2]<=kappa h^2. In particular no division by a
small initial-time normalization remains.

APG5 gives
Ent(n||m)<=c_h[KL(Q_h||P)+1/e+log_+c_h]. Finally REG's pointwise
comparison psi(r)<=r log r+1 and mass(m)<=2 show AOE2. All constants
are uniform in the initial probability and in the physical spatial
blur. At s=0 the recent measure vanishes and the assertion is trivial.

## AOE5. What this advances and what remains

This proves a uniform physical-weight entropy bound after enough
independent future observation for the ACTUAL unrestricted adapted
law. The state-dependent insertion response is paid by a martingale
coupling; it is not suppressed or replaced by a deterministic shift.

For a fixed ell>0 the right side stays bounded as h decreases. Thus,
if the exact-base physical entropy diverges in the singular-source
scenario, its information is lost between the diagonal and any
fixed positive future-observation horizon. PWT8 identifies that loss
with the integral of the terminal tilted heat loss, with coefficient
one. AOE2 therefore does not produce a strict coefficient in the
physical gate. At ell comparable to h its bound is h^(-1/alpha),
which is much worse than the generic logarithmic entropy ceiling.

The missing task remains a same-actual-law control of the critical
near-diagonal observation loss/current balance. AOE2 supplies a
rigorous bounded far endpoint and a quantitative transition scale
for such an argument; it cannot be passed to ell=0 uniformly.
