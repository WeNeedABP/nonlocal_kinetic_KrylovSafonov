# A drift-free bounded-mark graph reduction and an actual annular covariance floor

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **BJM27**, version 1.
Status: complete proposed auxiliary reduction and conditional covariance
lemma; independent audit requested. No no-segregation theorem is claimed.

The Gaussian natural drift can be removed exactly AFTER an exact spatial
color graph has been obtained. The price is a different actual auxiliary
law: an original even row with its large marks deleted by a finite-rate
likelihood. Its full velocity is a martingale with bounded jumps. It has
no global fresh-velocity reset, but an actual constant annular INCREMENT
channel supplies a Gaussian-output covariance floor. Its affine collision
term is exactly negative work, with no unbounded force remainder.

This is a zero-event reduction. It does not transfer a quantitative
prelimit native fidelity estimate through an unbounded reciprocal
likelihood, and it does not modify the complete original target row.

## 1. Exact input and graph-preserving changes of actual law

Suppose an ACTUAL conservative Gaussian natural cohort is available,
with true original birth records (S,X_S,I), independent fresh velocity

    eta(v)=g(v)^2/int g^2,   g(v)=c exp(-a|v|^2),

and full predictable natural row

    Q_t(dw)=q_t(w)g(V_(t-)+w)/g(V_(t-))nu(dw),
    nu(dw)=|w|^(-D-sigma)dw,
    lambda<=q_t(w)=q_t(-w)<=Lambda, 0<sigma<2.       (BJM1)

It has the correct canonical natural drift and the actual kinetic
integral. The row may retain history. Keep the original source measures
and color masses, normalized only as already declared. Work up to a
fixed elapsed horizon H, with physical time S+r, and suppose a fixed
Borel bit theta satisfies on a retained physical strip J

    I=theta(S+r,PX_r) for dr dP-almost every path/time. (BJM2)

The projection P has norm at most one. Such an input is supplied by
the GPC actual-path interface together with its SEPARATE graph input;
GFS can also be used at its stated forward-curve scope. Neither
interface alone asserts BJM2.

First apply the exact GLG reciprocal, including its initial eta-to-r
tilt, where `r=g/int g`. This gives an equivalent ORIGINAL even-row
law P^o on the same paths, whose initial law is the same birth-record
law tensored with r. The initial record law and original relative
color weights are unchanged, because the initial velocity tilt has
mean one separately under the independent eta receiver. Keep that
receiver mixed; do not condition on its realized velocity.

The fixed zero event BJM2 is preserved by equivalence. This assertion
does not require a uniform upper bound on the reciprocal density.

Now mark all ORIGINAL jumps with |w|>1. Their actual predictable
intensity satisfies

    lambda_>(r)=int_(|w|>1)q_r(w)nu(dw)<=C_(D,sigma)Lambda.

The finite-channel density

    L_r=exp(int_0^r lambda_>(s)ds)1_(N_>(r)=0)       (BJM3)

is a bounded nonnegative martingale on [0,H]. Its stochastic jump
identity removes precisely this finite channel. The resulting law
P^b is absolutely continuous with respect to P^o and has unchanged
initial records and independent Gaussian r receiver. It preserves
BJM2 and has the ACTUAL full retained generator

    L^b_q phi(v)=int_(|w|<=1)
          [phi(v+w)-phi(v)-w.grad phi(v)]q_r(w)nu(dw).
                                                          (BJM4)

The increment-even truncation has zero canonical drift and zero
FULL first-moment drift. There is no hidden drift left from deleting
the original large marks: those marks were uncompensated in the
radius-one convention. The true large-jump overshoots were present
in the original laws; BJM3 is an explicit subsequent change of law,
not a silent clipping inside a full-row identity.

Thus a no-segregation theorem for the actual bounded-mark martingale
class BJM4, from these Gaussian product births, would also exclude
the exact native graph BJM2. The argument below supplies useful
estimates for that reduced problem but does not prove that theorem.

## 2. Martingale moments and an actual additive annular channel

Under P^b,

    V_r=V_0+int_0^r int_(|w|<=1)w(N-q_s nu ds),
    lambda c_(D,sigma) Id<=Gamma_r
           :=int_(|w|<=1)ww^T q_r(w)nu(dw)
                         <=Lambda c_(D,sigma) Id.    (BJM5)

In particular V is square integrable and has zero conditional
increment mean. The original Gaussian r is centered, so

    E[V_r|S,X_S,I]=0,                              (BJM6)

with the fresh receiving velocity still mixed. This holds for each
original record fiber for which the conditional law is defined.

There are uniform exponential maximal moments

    E exp(c sup_(0<=r<=H)|V_r|)<=C_(c,H), every fixed c>0. (BJM7)

One direct proof uses, for a unit vector e and fixed z>0,

    L^b_q exp(z e.v)
       <=K(z)exp(z e.v),
    K(z)=Lambda int_(|w|<=1)[cosh(z e.w)-1]nu(dw)<infinity.

The corresponding exponential supermartingale gives a maximal
one-sided tail for `e.(V_r-V_0)`. Apply it in the finitely many
coordinate directions, choose z larger than the desired exponent,
and integrate the tail. The initial Gaussian has the necessary
exponential moments. This proof works for predictable rows and
requires no common Markov selection. A quadratic-exponential
maximal moment is NOT asserted for this bounded-jump law.

Fix the symmetric annulus E={1/4<|w|<1/2} and let

    a_0=(lambda/2)int_E nu(dw),
    kappa(dw)=1_E nu(dw)/int_E nu.                  (BJM8)

The actual retained jump row contains the constant finite channel
`a_0 kappa(dw)`. Mark it by predictable thinning of the actual
jump measure, using independent mark uniforms if needed. Its
fresh INCREMENT W_0 has law kappa, independent of the incoming
record. This is not a fresh absolute velocity and is not called
the old eta receiver. The channel is symmetric and centered, so
removing it leaves an even residual row with zero full drift.
Its remaining bracket is uniformly bounded. The same conclusions
hold after conditioning on an incoming history.

The annular flagged count has constant rate a_0. Its exact last-mark
formula consists of the ordinary incoming history law, `a_0 ds`,
fresh kappa(dw_0), and the actual residual continuation with factor
`exp[-a_0(t-s)]`. No original birth or color is restarted.

## 3. Gaussian observation and an integrable output weight

After all declared original births, work at a physical time t with
all ages in [tau_*,H], tau_*>0. Observe

    Y=PX_t+epsilon Z,   Z~N(0,Id_m),
    0<epsilon<=epsilon_0,

with independent observation noise. Let rho_i(y) be the joint
density of Y and I=i, rho=sum_i rho_i, and pi_i=rho_i/rho. Write
E_(i,y), E_y for the corresponding posterior expectations. Put

    V_*=sup_(S<=s<=t)|V_s|,
    M_i(y)=e+E_(i,y)exp(c_0[V_*+|Z|]),
    M(y)=sum_i pi_i M_i=e+E_y exp(c_0[V_*+|Z|]).    (BJM9)

For a fixed c_0>0, BJM7 and the independent Gaussian noise give

    int rho M<=C_H.                               (BJM10)

There is no spatial moment assumption. The bound is uniform in
the actual original birth location and in its unchanged mixture.
The logarithmic estimates below hold almost everywhere in the
relevant positive copied density.

## 4. A last annular mark gives conditional covariance

For every original color with positive posterior mass,

    Cov_(i,y)(V_t)>=
         [c epsilon/(1+log M_i(y))^2] Id_D.         (BJM11)

The proof uses the fresh increment channel BJM8, not a nonexistent
global fresh-velocity reset for the truncated law.

Fix i,y. Set ell_i=1+log M_i and

    delta=c_1 epsilon/ell_i^2.

Choose c_1 and epsilon_0 so that delta<=tau_*/2 and delta is below
the structural small time used in the post-mark Gram estimate.
Conditional exponential Markov shows that

    V_*+|Z|<=C_0 ell_i                            (BJM12)

has posterior probability at least 3/4 for a fixed large C_0. For
s in [t-delta,t], write D_s=P(X_t-X_s). Then
`|D_s|<=delta V_*`. The exact Gaussian likelihood ratio is

    k_epsilon(y-PX_s)/k_epsilon(y-PX_t)
      =exp[-Z.D_s/epsilon-|D_s|^2/(2epsilon^2)].    (BJM13)

On BJM12 its exponent is bounded in absolute value, because
`(delta/epsilon)ell_i^2=c_1`. It also implies

    |V_(s-)|<=C_2 ell_i,
    |y-PX_s|<=C_2 epsilon ell_i.

Thus the ACTUAL ordinary incoming phase marginal obeys

    E[1_(I=i) k_epsilon(y-PX_s)1_(G_s)]
                                     >=c rho_i(t,y),       (BJM14)
    G_s={|V_(s-)|<=C_2 ell_i,
                      |y-PX_s|<=C_2 epsilon ell_i}.

At deterministic s the pre- and post-jump values coincide almost
surely; the pre-jump version makes the gate predictable in the
mark compensation. The future event BJM12 is used ONLY to prove
the lower bound BJM14. It is discarded before applying the
last-annular-mark formula. The actual gate G_s is an incoming
one depending on the fixed output and the original history.

Let v be any incoming velocity and draw w_0 from kappa. After that
mark, run the actual residual law, stopped if |V_u-v|>2. Its
initial increment has size below 1/2. Uniform residual bracket
bounds and the zero drift give a stopped maximal increment square
of order t-s and exit probability of the same order. Consequently,
for every real A and vector b,

    int kappa(dw_0) E_res[(A+b.V_t)^2;
                              sup_(s<=u<=t)|V_u-v|<=2]
                         >=c[(A+b.v)^2+|b|^2]            (BJM15)

for a sufficiently small structural t-s. Indeed kappa is centered
and has a fixed positive covariance. Its exact initial Gram is
`(A+b.v)^2+b^T Cov(kappa)b`. The stopped fluctuation loss is
O(t-s)|b|^2 and the removed exit part is
`O(t-s)[(A+b.v)^2+|b|^2]`; both are absorbed. Constants are uniform
in v and in all incoming histories, since BJM4 has uniform retained
bracket and zero drift at every sender.

On G_s and the retained event in BJM15, the endpoint displacement
has magnitude at most `delta(C_2 ell_i+2)`. Its incoming normalized
distance to y is at most C_2 ell_i. Therefore the endpoint Gaussian
likelihood is bounded below by a structural multiple of the incoming
one, again using delta ell_i^2/epsilon=c_1.

Pass this lower kernel weight through the nonnegative quadratic
loss, apply BJM15, and retain only its |b|^2 term. Integrating the
last-annular-mark measure and BJM14 over a window of length delta
gives

    E[1_(I=i)k_epsilon(y-PX_t)(A+b.V_t)^2]
                      >=c delta rho_i(t,y)|b|^2.   (BJM16)

Minimization over A proves BJM11. In contrast to a fresh ABSOLUTE
velocity reset, this additive channel does not provide the stronger
`Id+mu_i mu_i^T` covariance statement of GOL; none is claimed.

## 5. Exact drift-free affine collision and priced pressure

At the same output let the full-V affine fit of the ORIGINAL bit be

    F_y(V)=p+b.(V-mu),
    e=I-F_y(V), R_y=E_y e^2,
    r=p(1-p), Delta=mu_1-mu_0,
    W=sum_i pi_i Cov_(i,y)(V).

The original two-color identities are

    tau=1-b.Delta in [0,1], R_y=r tau,
    e=tau(I-p)-b.(V-mu_I), b^T W b<=R_y.           (BJM17)

Select a posterior color of mass at least 1/2 only inside the
covariance proof. Since M_i<=2M, BJM11 gives

    W>=c epsilon/[1+log(2M)]^2 Id,
    |b|^2<=C epsilon^-1[1+log(2M)]^2 R_y.          (BJM18)

The exact physical collision identity is especially simple:

    -partial_t R|collision=-J,
    J=int rho(y) E_y[b(y)^T Gamma_t b(y)]dy,
    c_lambda int rho |b|^2 <=J<=C_Lambda int rho |b|^2.
                                                          (BJM19)

There is no term involving L_Q V: under this actual auxiliary law
the FULL velocity drift is zero. The identity retains all marks
of BJM4 and its entire bracket. It is not an identity for the old
Gaussian natural row, which still has its unbounded drift.

For completeness, define the usual projected transport pressure

    A=V-mu, Sigma=Cov_y(V),
    H_y=E_y[e(PA) tensor A],
    calP=int rho |H_y Sigma^(-1/2)|^2.

Conditional exponential Markov and BJM9 give
`E_y|V|^q<=C_q[1+log M]^q`, with the same summed bound for
`V-mu_I` when q>=1. The conditional affine Bessel inequality,
split into the two terms of BJM17, therefore gives

    calP_y^(binary)
                 <=C R_y[1+log(M/R_y)]^2,
    calP_y^(slope)
                 <=C |b|^2[1+log M]^4
                 <=C epsilon^-1 R_y[1+log(2M)]^6.  (BJM20)

For the first line, the two conditional velocity second moments
cost `log^2(M/pi_i)`; their binary variance weights are r times
the opposite color probabilities. Bounding their sum by
`C[1+log(M/r)]^2` and using R_y<=r proves the display. For the
second line use Cauchy--Schwarz on the two fourth moments before
inserting BJM18. No inverse rare-color probability enters a
summed centered moment.

Let R=int rho R_y. The elementary weighted exponential-tail
argument used in GOL, with 0<=R_y<=1/4 and int rho M<=C_H, yields

    calP<=C(1+epsilon^-1)R[1+log(C_H/R)]^6,        (BJM21)
    E e^4<=C R+C epsilon^-2 R[1+log(C_H/R)]^8.     (BJM22)

For the binary logarithm squared, use the same tail argument for
the weight R_y and split log(M/R_y) into log M+log(1/R_y);
`r log^2(1/r)` has a concave majorant on [0,1/4] comparable to
`r[1+log(1/r)]^2`. For the fourth residual, first bound it
conditionally by `C R_y+C epsilon^-2 R_y^2[1+log(2M)]^8`, then
use R_y^2<=R_y/4 before integrating. Thus no bounded residual
or spurious global R^2 factor is assumed.

## 6. What this actually removes and what it leaves

BJM moves the exact graph problem to a law with Gaussian product
birth, exponential maximal velocity moments, a true additive
annular channel, and exactly dissipative affine collisions. It
supplies the missing covariance input for Gaussian observations
despite the loss of a global fresh-velocity reset. This is a new
interface for that graph problem; it is not a new target theorem.

In particular the retained graph is still a Borel function of TRUE
physical time and position. BJM does not pass it to a ballistic
or Brownian limit. Its annular proof makes an inequality for an
actual incoming phase marginal, not a normal trace at a crossing.

The pressure bound BJM21 has a non-Osgood logarithmic power, and
the Gaussian heat/noise derivative remains an additional term in
any moving-observation ledger. The absence of an affine physical
force does not by itself control that noise term or propagate a
positive coarse face to zero observation width. A complete Gaussian
or frequency-block argument for THIS drift-free actual class is
the next obligation. The Student version would still retain its
known exact boundary power.

The initial reciprocal and large-mark deletion were made only
after an exact graph was available. Quantitative prelimit native
error budgets under these new laws have not been proved here.
Any attempt to use them before that limit must pay the actual
likelihoods rather than treating graph preservation as a uniform
fidelity estimate.

## 7. Provenance

The full sources used are GLG27 v1,
`root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
`6b1c9bd46e05b4bc651b473158e90b86c73b57b8`; GPC27 v1,
`joint_current_gaussian_actual_marked_path_compactness.md`,
`301bfae1437c5d54038be06fd6d1299c1e8f1605`; and GOL27 v1,
`joint_current_gaussian_posterior_covariance_and_output_logs.md`,
`68924e484bdf5e6ffd40da854d269623f7288112`. The last two were
independently audited here at blobs
`ba296b697aa9cea88251fe042f67a82667d0c938` and
`5dfafe4d9ccc1c1b39f6e1956dca6c93a6dc0b0d`, respectively.

The finite-band deletion itself is inherited and has already been
used in the repository's full-row support and Borel-transfer tests.
What is derived here is its exact original-color, drift-free
affine-law interface together with the actual annular Gaussian
posterior covariance argument and its explicit logarithmic costs.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
