# Actual recent Brier losses have an Osgood-compatible logarithmic moment condition

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: BLC26, version 2.
Status: complete same-prior auxiliary candidate; independent audit requested.
No estimate for the signed HBT21 source-minus-square is claimed.
Version 1 is preserved in versions/ at exact blob
cd41344fc3d6dbb9fe0836b556d3b3a86bce349d. Version 2 changes only
the identifier from RLC26 to BLC26, avoiding an existing identifier.

The conclusion is for the EXACT HVR seeded recent population, its
original birth record, its genuine product source, and its SAME
tempered ballistic observation. It uses no lower-order residual
condition, no density of an actual spatial law, and no uniform
uncopied conditional covariance floor. Every actual future mark
remains. The bound is logarithmic and risk-weighted; it is not a
uniform linear risk clock.

## 1. Native populations and the precise moment matrix

Keep NLA/HVR's normalized first-product cohort. Its observed birth
record S has probability measure kappa(dS). Conditional color
masses are m_i(S), i=0,1, with m_0+m_1=1 almost everywhere.
The initial spatial distributions have one fixed compact support,
and the initial natural velocity has the common density eta.
All actual constructed original rows obey the full stable bounds
and increment evenness; no extra regularity constant is used.

Let mu_(i,S,c) be the actual natural color law at physical time S+c,
and put

    B_(i,S,c)=Pi mu_(i,S,c)=m_(i,S,c)(dx)eta(v)dv,

    nu_(h,i,S,c)=exp(-c/h)mu_(i,S,c)
       +int_0^c h^(-1)exp(-u/h)
                  (Q^g_(S+c-u,S+c))^*B_(i,S,c-u)du.       (BLC1)

The total mass of each measure at this fiber is m_i(S).
This is a positive mixture of actual source continuations, not a
new physical process with reset rate 1/h.

Fix 0<c0<c1<=A and 0<h<=1. Use the TBC observation

    O=X+tau V+W_tau,
    W_tau=int_0^tau r dS_r^copy,
    copy Levy measure A0< w >^(-d-sigma)|w|^(-d-sigma)dw,
    a_tau=tau^(1+1/sigma),       0<tau<=1.                (BLC2)

The physical age satisfies c in [c0,c1]. In HVR's fine strip this
is automatic for L in [L0,2L0], c=L-tau and tau<=L0/2, with
c0=L0/2. The original S remains observed; later reset ages remain
latent.

Write P_i(S,y) for the colored output densities of nu_h, P=P_0+P_1,
p=P_1/P, and

    r(S,y)=P p(1-p),       B=int r dkappa dy.              (BLC3)

For a velocity define

    a(v)=(1,v) in R^(d+1),       omega(v)=exp(-|v|^2),
    G(v)=omega(v)a(v) tensor a(v).

One has 0<=G(v)<=I because exp(-|v|^2)(1+|v|^2)<=1.
For each nonzero color fiber let

    A_i(S,y)=E_(nu_h)[G(V)|S,O=y,I=i].                    (BLC4)

The matrix on the EXACT squared Brier-loss measure is

    A_loss(S,y)
       = E[(I-p)^2 G(V)|S,O=y]/[p(1-p)]
       = p A_0+(1-p)A_1.                                (BLC5)

The color weights are reversed. No change of observation prior
or refitting on a selected subpopulation is involved. Where
p(1-p)=0 its value is irrelevant to every risk-weighted integral.

The main conclusion is

    BOX:
    int r(S,y) [-log det A_loss(S,y)] dkappa dy
       <=C B[1+log(1/tau)+log(e/B)].                      (BLC6)

The zero-risk case has both sides zero. Constants are uniform in
h, the native classical index, c in [c0,c1], and the observation
floor tau. They depend on the fixed native entrance/source data.
All eigenvalues of A_loss are in (0,1] on its nonzero loss support.

## 2. Uniform actual recent phase-box support

Choose d+1 velocity centers

    v^0=0,       v^j=e_j, j=1,...,d,

and a sufficiently small fixed radius rv>0. Choose a fixed spatial
radius rx>0. There is a constant c_box>0 such that

    nu_(h,i,S,c)(B_rx(0) times B_rv(v^j))
                         >=c_box m_i(S)                (BLC7)

for all the declared parameters, every j, and both colors.
The literal source B_(i,S,c) has the same type of bound.

Here is the full same-law proof. Fix
u0<=min(c0/2,1), small enough as specified below. For every
u in [0,u0], the ordinary parent age c-u lies in [c0/2,c1].
Apply IFC's original-law compact-path spatial reachability from
the actual first birth, after restricting only its initial eta
velocity to one fixed compact of positive mass. The original
initial spatial support is compact. On IFC's successful event
both initial and endpoint velocities lie in fixed compacts.
The exact natural density

    g(V_(S+c-u))/g(V_S)
                     exp[-int_S^(S+c-u) V_g(t,Z_t)dt]

is bounded below on that event. Hence, uniformly in u,S,c,i,

    m_(i,S,c-u)(B_(rx/2)(0))>=c_x m_i(S).                 (BLC8)

This uses only the full original stable bounds and NLA's bounded
Student potential. No near-bit profile or conditional density
is used. The lower bound concerns the complete actual marginal;
the successful subevent is not a new population.

At the literal source, eta(B_(rv/2)(v^j)) is a fixed positive
number. Starting from any point in this smaller phase box, the
full ORIGINAL conditional maximal inequality gives

    P^q(sup_(0<=t<=u)|V_t-V_0|>rv/2)
                                <=C u rv^(-sigma).

Choose u0 so this is at most 1/2 for u<=u0, and also so that
u0(max_j|v^j|+rv)<=rx/2. On the complementary event the terminal
phase lies in B_rx(0) times B_rv(v^j). Its original and terminal
velocities stay in a fixed compact, so the same exact natural
density is bounded below. The probability of this event under
the unchanged natural continuation is therefore at least a
fixed positive constant. This proves

    (Q^g_(S+c-u,S+c))^* B_(i,S,c-u)
                   (B_rx(0) times B_rv(v^j))
                                  >=c m_i(S),          (BLC9)

for every u<=u0.

Since c>=c0>=2u0 and h<=1,

    int_0^u0 h^(-1)exp(-u/h)du
                     =1-exp(-u0/h)>=1-exp(-u0)>0.

Insert BLC9 into the positive mixture BLC1. The seed and all
other ages are nonnegative and remain in the full measure.
This proves BLC7 uniformly even as h decreases to zero.
For B_c itself use BLC8 at u=0 and the actual eta receiver.

The proof has not deleted an exit-causing receiver or conditioned
any source compensator on its future. It integrates actual source
laws against their given positive mixture weights.

## 3. Two already established full TBC kernel bounds

Put m=d+sigma. TBC's scaled density
khat_tau(z)=a_tau^d k_tau(a_tau z) satisfies

    khat_tau(z)>=c< z >^(-2m),
    ||khat_tau||_infinity<=C,              0<tau<=1.      (BLC10)

The first is exactly TBC12. For the second, TBC9 bounds the
bounded-jump component's Fourier transform by
C exp(-c|xi|^sigma); its density is uniformly bounded.
Convolution with the compound-Poisson probability in TBC11
does not increase that supremum. Thus no external heat-kernel
comparison is needed.

Rescaling BLC10 gives the convenient global bounds

    k_tau(z)>=c a_tau^(2m-d)< z >^(-2m),
    k_tau(z)<=C a_tau^(-d).                              (BLC11)

Indeed a_tau<=1 and <z/a_tau><=a_tau^(-1)<z>.
These bounds keep the exact tempered ballistic copy, not a
stable substitute or a newly chosen Student observation.

For |x|<=rx and |v|<=max_j|v^j|+rv, tau<=1 implies

    k_tau(y-x-tau v)
           >=c a_tau^(2m-d)< y >^(-2m).                 (BLC12)

All shifts in this step stay in one fixed compact.

## 4. Every color's copied Gram matrix has a polynomial lower bound

The finite family a(v^j) spans R^(d+1). Decrease rv once so that
for all zeta in R^(d+1) and all choices v_j in B_rv(v^j),

    sum_(j=0)^d |zeta dot a(v_j)|^2>=c_G|zeta|^2.        (BLC13)

For example the center Gram matrix is strictly positive. Each
perturbation is at most rv|zeta|; the elementary inequality
|A+B|^2>=|A|^2/2-|B|^2 preserves a fixed fraction of its smallest
eigenvalue when rv is small. The same estimate holds with the
infimum of each individual square over its velocity ball.

On the compact union of these balls, omega is bounded below.
The boxes are disjoint in velocity. BLC7, BLC12 and BLC13 show

    zeta^T [int G(v)k_tau(y-x-tau v)
                         nu_(h,i,S,c)(dx,dv)] zeta
       >=c m_i(S) a_tau^(2m-d)<y>^(-2m)|zeta|^2.        (BLC14)

The denominator satisfies

    P_i(S,y)<=C m_i(S)a_tau^(-d).

For m_i(S)>0, divide to obtain the uniform pointwise bound

    BOX:
    A_i(S,y)>=epsilon_tau(y) I,
    epsilon_tau(y)=c a_tau^(2m)<y>^(-2m).                (BLC15)

Reduce c so epsilon_tau(y)<=1. The initial color mass cancels
exactly. No lower bound on individual m_i(S) is required.
The same proof gives BLC15 for the literal product source's
own conditional matrices A_(B,i).

Since BLC5 is a convex combination, BLC15 also gives

    epsilon_tau(y)I<=A_loss(S,y)<=I.                    (BLC16)

This is a copied, scale-dependent bound. It degenerates as
tau tends to zero and gives no open-region floor for the
uncopied conditional matrix excluded by ECP.

The associated actual omega-weighted conditional velocity
covariance is also well defined. If A_loss has blocks

    [a00  b^T; b C],

then Sigma_omega=C/a00-b b^T/a00^2. Minimization over the
constant component in the Gram form gives

    a00 xi^T Sigma_omega xi
       =min_z (z,xi)^T A_loss(z,xi)
       >=epsilon_tau(y)|xi|^2.

Since a00<=1, Sigma_omega>=epsilon_tau(y)I. Its weight omega
has not been removed; the matrix is not an assertion about
an unweighted physical second moment at small stable order.

## 5. Native full tails and exact selection by the Brier loss

Fix any 0<p0<min(sigma,1). The actual parent and the recent
population have, uniformly in h and on the fixed strip,

    int (|x|^p0+|v|^p0) dnu_h <=C,
    int (|x|^p0+|v|^p0) dB_c <=C.                       (BLC17)

To check the tails without an unweighted first or second
moment, use NLA7. A natural product start eta is the exact
bounded-prefix transform of the original product start r:
its density is g(V_t)/a_* times exp(-int V_g), bounded above
on the fixed horizon. Original r has every p0<sigma moment.
The conditional stable maximal inequality gives the same
future increment moments. Integrating X'=V then pays the
position p0 moment from compact initial positions.

For a later literal reset start, apply that same argument
conditional on its actual parent position. Its bound is
C(1+|x_parent|^p0); the parent already has the stated moment.
The positive recent mixture has total mass one. This proves
BLC17 with no h^(-1) loss.

The copy also has uniformly bounded p0 moment. Its Levy
measure is bounded above by C nu_sigma, so the stable maximal
estimate for S^copy and integration by parts in BLC2 give

    E|W_tau|^p0
        <=C tau^p0 E sup_(r<=tau)|S_r^copy|^p0
        <=C tau^(p0(1+1/sigma))<=C.

Therefore the SAME output law obeys

    int <y>^p0 P(S,y) dkappa dy<=C,                     (BLC18)

and the literal product output satisfies the same bound.
This includes every actual physical and copy tail.

Because 0<=p(1-p)<=1/4, Jensen under the normalized ACTUAL
Brier-loss output measure yields, when B>0,

    (1/B) int r log<y> dkappa dy
       <=(1/p0)log[(1/B)int r<y>^p0 dkappa dy]
       <=(1/p0)log(C/B).                                (BLC19)

This is precisely where selecting by the Brier loss costs
log(1/B). No uniform conditional moment on that selected
measure is asserted. In particular near-bit fidelity cannot
be used to erase its normalization.

By BLC16, with n=d+1,

    -log det A_loss
       <=n log(1/epsilon_tau(y))
       <=C+C log(1/tau)+C log<y>.

Integrate against r and use BLC19. This proves BLC6.

The same calculation also controls
int r log(1+||A_loss^(-1)||), and the logarithmic condition
number of the omega-weighted covariance, with changed constants.

## 6. The source uses the CURRENT posterior, and it has its own exact bound

Let R_i be the literal product output densities at the same
S,c,tau, and let p=P_1/P remain the CURRENT recent posterior.
Put

    l_B(S,y)=sum_i R_i(S,y)(i-p(S,y))^2,
    L_B=int l_B dkappa dy,

    A_(B,loss)
      = [sum_i R_i(i-p)^2 A_(B,i)]/l_B.                 (BLC20)

This does NOT refit the source predictor. Wherever l_B>0 the
matrix is a convex combination of its two source color matrices.
Thus BLC15 and the product-output version of BLC18 imply

    int l_B [-log det A_(B,loss)] dkappa dy
       <=C L_B[1+log(1/tau)+log(e/L_B)].                (BLC21)

The bound even holds for any common measurable predictor in [0,1]
in place of p, because its squared color weights lie in [0,1].
Its total loss, however, is then that predictor's own source
loss, not the Bayes risk B.

This matters in HBT21:

    S_I-D_I=(B-L_B)/h-D_I.

There is NO permission to replace L_B by B in BLC21 or to
delete the incoming matrix by choosing an outgoing posterior.

## 7. What the logarithmic bound would pay, and what it does not

The weighted logarithm is not necessarily a uniformly bounded
LINEAR risk clock. Its normalized bound contains log(1/B).
This is nevertheless the Osgood dependence already admitted by
NOC's exact native criterion. Both 1+|log tau| and a constant
are integrable in physical reverse age on a fixed interval.

For example, a genuinely proved SAME-prior full ledger of the form

    dB <= C{B+int r[-log det A_loss]}d tau+de,

with every source term accounted for and a vanishing nonnegative
error measure, would reduce by BLC6 to

    dB <= C(1+|log tau|)B d tau
              +C B log(e/B)d tau+de.                    (BLC22)

NOC already proves the corresponding scalar comparison; GAC's
integrated fine face also contradicts a uniform positive risk
floor after that comparison. No new scalar Osgood theorem is
claimed here.

BLC22's FIRST displayed ledger is NOT proved by BLC6. In
particular BLC21 does not make the signed difference
(B-L_B)/h small, and a Brier-weighted log-moment bound supplies
neither a favorable source sign nor a legal cancellation with
D_I. A log-determinant potential has matrix/predictor derivative
terms which must be computed on these exact recent and incoming
measures. That is the next concrete action.

For comparison, a positive reciprocal power naturally incurs a
worse risk normalization. BLC15, BLC18 and Holder give, for
0<q<p0/(2m),

    int r ||A_loss^(-1)||^q
       <=C a_tau^(-2mq) B^(1-2mq/p0).                  (BLC23)

Its ratio to B has a negative power of B and a negative power
of the copy scale. Calling the unnormalized bound a tight
A-clock would be incorrect. The logarithm in BLC6 is the
specific improvement relevant to an Osgood ledger.

## 8. Provenance and limits

- IFC v1, 5adba58800b2772c59c101b9b80e2585390e0561:
  actual compact-path spatial support; its independent root audit is
  16419b906d46597c472a4c94db5d26783bde9312. Only fixed-radius
  positivity is needed here, not its sharp exponent.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  exact natural prefix, product receiver, full smooth actual futures.
- HVR v1, 39f5d7e13dbbb32466bbae912a7c1c5a05834c14,
  and HBT26 v1, a5ea5d5688beadd69fbd916179c24752334d5463:
  exact recent law and the still-unsigned immutable source.
- TBC, f23d3bc7796fb18dc49b423d1a43ad40fd456cfc:
  complete actual copy density and scaled lower/upper bounds.
  Its full source was reopened for this proof.
- YRS, 35035b6e14077793112b1d2b518ef18bf0f5a2cc:
  already records the reversed-color squared-loss mixture in its
  exact older-source reference experiment. Formula BLC5 is this
  elementary algebra on the DIFFERENT exact HVR recent prior.
- WPC, ef9838c4db8294f9d8ab31d6b5c99683bf64f41b:
  earlier actual terminal-weighted inverse-covariance estimates.
  They keep a spatial-only observation and require their stated
  weighted second moments. They are not substituted for BLC2.
- NOC, 560e5bbde0ca2be5cb3c47d942c5b3647661ec6f:
  the existing nonlinear native closing criterion, read completely.
- ECP26, 4d44f4f1ed39d2b5fd8475f2141b09d664812606:
  no uniform uncopied open-region moment floor follows from generic
  compact product sources. BLC15 degenerates with the copy and is
  fully compatible with that obstruction.

This note establishes an actual copied logarithmic conditioning
bound, including current source loss, on the original recent
population. It does not establish BLC22's full signed ledger,
an ordinary spatial density, a new absolute-continuity theorem,
or the unrestricted Holder target.
