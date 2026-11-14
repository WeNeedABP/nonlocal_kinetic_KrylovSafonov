# A commensurate graph has all-scale likelihood spread and linear amplitude loss

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **CGL**, version 1.
Status: complete frozen-prior countercalibration; independent audit requested.

At stable order sigma=1, one compact nonproduct phase prior has BOTH a
linear logarithmic-age amplitude loss and a uniform power small-ball
bound for every phase projection under every allowed positive kinetic
likelihood, at every age. Independent smooth phase convolution preserves
the small-ball constants uniformly. This separates that posterior-spread
premise, even with compact support, from the desired amplitude budget.
No admissible kinetic evolution or native failure sequence is constructed.

## 1. Exact conclusions

Fix 0<kappa_0<kappa_1 and a finite upper age H>0. There exist a compact
probability mu on R_x times R_v, one smooth compactly supported velocity
label c(v) in [0,1] which is exactly a fair bit on mu, and constants
a_*,C_*>0 such that the FULL real Cauchy observation

    Y_(h,kappa)=X+hV+S_(kappa h^2)

has quadratic posterior potential V_mu,c as in GGP1 and

    int_(h_f)^H [V_mu,c(h,kappa_0)-V_mu,c(h,kappa_1)]dh/h
                         >=a_* log(H/h_f)-C_*.       (CGL1)

The same prior also satisfies the following all-scale likelihood bound.
For every A_0<infinity there is C_(A_0)<infinity such that, for every
0<h<=1, every positive C1 likelihood L with

    h^2 |partial_x log L|+h |partial_v log L|<=A_0
                         on the full phase plane,   (CGL2)

every unit vector (a,b), every z in R, and 0<epsilon<=1, its normalized
posterior obeys

    [int L 1_{|aX/h^2+bV/h-z|<=epsilon} dmu]/[int L dmu]
                                      <=C_(A_0) epsilon^(1/6). (CGL3)

The integrals are finite and the denominator positive, for example for
bounded positive L. Since the prior is compact, positive C1 L is already
bounded on its support. A different finite upper age changes only the
constant. All coordinates, projections, and likelihoods in CGL3 refer to
the SAME prior; the likelihood may depend on h and on its output center.

If mu is convolved with ANY independent phase probability, CGL3 remains
valid with the same constants whenever the likelihood integrals exist.
In particular compact smooth approximate identities produce smooth
compact phase priors with uniform CGL3 and common compact support. For
any finite number of the bands furnishing CGL1, a sufficiently small
mollifier preserves their total amplitude loss and the same smooth bit.
Thus no uniform amplitude bound follows from CGL3 and compact support.

The exponent 1/6 is a proved convenient power, not an optimal claim.
The result has the qualitative posterior small-ball form of KLP, but
does NOT assert KLP's actual-law construction, its complete reference
comparison family, or genuine product-source chronology.

## 2. Exact commensurate recursive prior

Choose an odd integer m, eventually sufficiently large, and set

    r=1/m,        D_0=1-r,
    h_n=m^(-n),   delta_n=m^(-2n),   rho_n=h_n,
    x_*=delta_1/(2D_0),       J=[x_*,x_*+1).
                                                            (CGL4)

Take the initial velocities on J to be

    V_0^0(x)=-x,       V_1^0(x)=D-x,       D=5/2,

and extend both periodically to R. Their period-boundary jumps are
positive and equal to one. Their difference is D everywhere. For
theta_0=0, theta_1=1/2 use the same nearest-grid convention as GLB/GGP:

    Q_(delta,theta)(z)=delta[floor(z/delta-theta+1/2)+theta],
    R_i^n(x)=Q_(delta_n,theta_i)(x+h_n V_i^(n-1)(x)),
    V_i^n(x)=[R_i^n(x)-x]/h_n.                      (CGL5)

Rounding gives ||V_i^n-V_i^(n-1)||_infinity<=rho_n/2. Therefore the
velocities converge uniformly to periodic bounded functions V_i, with

    ||V_i-V_i^n||_infinity<=rho_n/[2(m-1)],
    ||V_i-V_i^0||_infinity<=1/[2(m-1)].              (CGL6)

Because h_n D/delta_n=m^n D is a half integer for odd m,

    Q_(delta_n,1/2)(z+h_nD)=Q_(delta_n,0)(z)+h_nD.

Induction gives V_1^n=V_0^n+D and identical color parent partitions at
EVERY level, also V_1=V_0+D. Let X be uniform on J and I be a fair
independent bit; define V=V_I(X) and mu=Law(X,V). For large m the two
velocity ranges are separated compact intervals. Choose one fixed
smooth compactly supported c(v) equal to zero on the full color-zero
range and one on the full color-one range, including all finite stages.
This gives the bit asserted in Section 1.

## 3. Every parent has exact full children

There are no arbitrarily small truncated parents in this special model.
At level one the pre-round map on J is D_0 x+r B_i, where B_0=0 and
B_1=D. At x_* its value divided by delta_1 is

    1/2+mB_i.

For i=0 this is a theta_0 grid boundary. For i=1 it is an integer,
hence a theta_1 grid boundary. Its total increase on J is

    D_0/delta_1=m^2-m,

an integer. Thus level one consists of m^2-m complete cells, each of
length delta_1/D_0, with the same boundaries for both colors.

Suppose a complete level-n parent has R_i^n=delta_n(k+theta_i), and
its level-(n-1) ancestor has R_i^(n-1)=delta_(n-1)(l+theta_i). Its
endpoints have the form

    x=[delta_n(k+theta_i +/-1/2)
                            -r delta_(n-1)(l+theta_i)]/D_0.

The next pre-round value at either endpoint, divided by delta_(n+1),
is exactly

    (m^2+m)(k+theta_i) +/-m^2/2-m^3(l+theta_i).       (CGL7)

For odd m this is congruent to theta_i+1/2 modulo one, for BOTH colors.
On the parent, the next pre-round map has slope D_0 and total increase
delta_n=m^2 delta_(n+1). Hence it has exactly m^2 complete children,
each of length delta_(n+1)/D_0. Induction proves that every level-n
parent has length delta_n/D_0 and that their number per period is

    N_n=(m^2-m)m^(2n-2)=D_0/delta_n.                (CGL8)

All endpoint and digit-expansion ambiguities have uniform-X measure zero.
They have no effect on any stated prior or likelihood integral.

## 4. Exact residual law in every kinetic parent

Fix a level-n parent, let x_C be its left endpoint, and normalize

    u=D_0(x-x_C)/delta_n in [0,1].

Conditional on this parent, u is uniform. Its base-m^2 digits d_j are
independent uniform elements of {0,...,m^2-1}. At step n+j the normalized
rounding error is 1/2-{m^(2j)u}. The finite-stage velocity is
V_i^n(x)=v_C-rho_n u/D_0. Summing its subsequent errors gives

    V_i(x)=v_C-rho_n u/D_0
               +rho_n sum_(j>=1) m^(-j)(1/2-{m^(2j)u}). (CGL9)

Define W(u)=sum_(j>=0)m^(-j)(1/2-{m^(2j)u}). Expanding the base-m^2
digits and summing the geometric coefficients gives the exact identity

    W(u)=m/[2(m-1)]
                 -[sum_(j>=1)d_j m^(-j)-u]/(m-1).

In CGL9 the remaining u term cancels the inherited affine slope.
Consequently the conditional graph law is EXACTLY

    X=x_C+delta_n U/D_0,
    V=v_C+rho_n/[2(m-1)]-rho_n Y,
    U=sum_(j>=1)d_j m^(-2j),
    Y=[sum_(j>=1)d_j m^(-j)]/(m-1).                 (CGL10)

Write each d_j=m a_j+b_j. All a_j,b_j are mutually independent and
uniform on {0,...,m-1}. Thus

    A=sum a_j m^(-j),       B=sum b_j m^(-j)

are independent uniform random variables on [0,1], while

    U=T_A(A)+T_B(B),
    T_A(A)=sum a_j m^(1-2j),
    T_B(B)=sum b_j m^(-2j),
    Y=(mA+B)/(m-1).                                  (CGL11)

The two Cantor embeddings T_A,T_B are functions of their own digit
streams. The independence of A and B is retained; they are not being
treated as independent of U. Formula CGL10 is the same in every parent
and color, up to its displayed translation and kinetic rescaling.

## 5. Uniform small balls for every projection of the residual model

For every unit vector (a,b), every z, and 0<epsilon<=1,

    P{|aU+bY-z|<=epsilon}<=C_m epsilon^(1/6).          (CGL12)

Condition on B. The remaining random part is

    a T_A(A)+[b m/(m-1)] A,

up to an irrelevant constant. Let L=b m/(m-1). On an m-adic interval
of A of length m^(-k), the oscillation of T_A is at most C_m m^(-2k).
Choose k so that m^(-2k) is comparable, with factors depending only
on m, to epsilon.

If |b|>=epsilon^(1/3), then on each of the m^k intervals the small-ball
condition places the LINEAR term L A in an interval of length at most
C_m epsilon. Its A-measure is therefore at most C_m epsilon/|L|,
regardless of the sign or internal oscillation of the Cantor term.
Summing over m^k<=C_m epsilon^(-1/2) intervals gives

    P<=C_m epsilon^(1/2)/|b|<=C_m epsilon^(1/6).       (CGL13)

If |b|<epsilon^(1/3), then |a| is bounded below for sufficiently small
epsilon. The law of T_A(A) is a strongly separated m-branch Cantor
probability of contraction m^(-2). It satisfies the elementary interval
bound P(T_A in J)<=C_m |J|^(1/2): at the level whose cylinder diameter is
comparable to |J|, only a bounded number of separated cylinders can
intersect J, and each has mass m^(-k). Since the bounded perturbation
L A has magnitude at most C_m epsilon^(1/3), the small-ball event is
contained in a T_A interval of length C_m epsilon^(1/3). Its probability
is at most C_m epsilon^(1/6). Larger epsilon are covered by increasing
the constant. Integrating the conditional bounds in B proves CGL12.

This proof permits either sign and every cancellation between a and b.
It uses a full interval estimate for the Cantor marginal, not pointwise
Fourier decay. By rescaling the coefficient vector, the same conclusion
holds with a constant depending on a positive lower bound for its norm.

## 6. All physical ages and positive-likelihood normalization

For 0<h<=h_1 choose n>=1 with h_(n+1)<h<=h_n. Write t=h_n/h, so
1<=t<m. In a level-n parent, the normalized phase projection is,
up to translation,

    a X/h^2+b V/h=(a t^2/D_0)U-(b t)Y+constant.       (CGL14)

The coefficient map has smallest singular value at least one and
largest at most a fixed C_m. Hence CGL12 supplies the same structural
small-ball bound in EVERY parent. For h_1<h<=1 use level one instead;
then 1/m<=t<1, so the smallest singular value remains bounded below
by a positive constant depending only on m. This covers all 0<h<=1.

Every chosen parent has X-diameter at most C_m h^2 and V-diameter at
most C_m h, by CGL10. Under CGL2 the likelihood therefore changes by
at most a factor exp(C_m A_0) between ANY two points of that parent.
Consequently the likelihood-conditioned small-ball probability within
that parent is at most exp(C_m A_0) times its unweighted probability.
Mix these bounds using the ACTUAL posterior parent and color weights,
which sum to one. This proves CGL3 with its full denominator intact.

The argument does not bound a posterior by an unweighted prior mass
without normalization. It first proves a uniform normalized bound on
each genuine parent, then averages the resulting conditional probabilities.

If Z is any independent phase shift, condition on Z=z and replace L
by L_z(x,v)=L(x+z_x,v+z_v). Its normalized log-derivative bound is
unchanged, and the projected slab center is translated. CGL3 applies
to each component with the same constant. Mixing with weights
proportional to P_Z(dz) int L_z dmu proves the convolution assertion
in Section 1. No derivative of the convolution density is required.

## 7. The same graph has a linear amplitude budget obstruction

The GLB one-step proof extends verbatim from its convenient near-0/near-1
velocity bounds to the following explicit hypotheses:

    sup_i ||v_i||_infinity<=C_v,
    c_v<=v_1(x_1)-v_0(x_0)<=C_v  for all x_0,x_1.     (CGL15)

Indeed bounded velocities are used only for the old-parent boundary
speeds, while the positive cross-color gap is used exactly in GLB16--17
to bound the relative phase derivative above and below. No other part
of GLB uses proximity to the numerical velocities zero and one. Its
circle density constants depend on rounding geometry, not on those
velocity centers.

In the current construction, V_0^0 ranges over an interval of length
one, every later deviation is at most 1/[2(m-1)], and the color gap is
D=5/2. For all sufficiently large m, CGL15 therefore holds with fixed
constants, for example c_v=1 and C_v=4, independently of the stage.
All other GLB hypotheses hold: periodicity, positive jumps, the parent
slope -1/h_(n-1), integer delta_n^(-1), and the bound N_(n-1)<=1/delta_(n-1).

Choose odd m sufficiently large for GLB's parameter order. It yields
a positive gap on each band h=(1-epsilon)h_n with epsilon in one fixed
subinterval of (0,1/20), for every sufficiently large n. The uniform
limit error CGL6 shifts outputs by O(delta_n/m), paid by the full Cauchy
L1 translation bound and the quadratic perspective at both amplitudes.
Increasing m first makes this error smaller than the fixed band gain.

The prior on the real interval J has the same periodized output. At
age h, remove an O(h) boundary portion of uniform X and the FULL Cauchy
tail |S_(kappa h^2)|>h, whose probability is O(h). Outside those events
the real output and its period representative agree after the fixed
translation x_*. The full two-color L1 and perspective comparison
therefore costs O(h), as in GGP18--19. It preserves all sufficiently
fine positive band gains. The geometric bands are disjoint and their
number above h_f is log(H/h_f)/log m minus a fixed constant. Exact
nonnegativity of the WHOLE amplitude gap at other ages now gives CGL1.

Finally use compact smooth phase convolution at radius eta. The velocity
plateaus of c are kept unchanged by choosing eta sufficiently small.
For a fixed h_min>0, the coupling changes the focal output by at most
eta(1+h); full Cauchy translation and the perspective bound give an
integrated comparison at most C_H eta h_min^(-2). Choose eta AFTER the
desired finite prefix. The finitely many positive bands persist, while
CGL3 remains uniform by Section 6. All these smooth priors have one
common compact support and hence uniformly bounded moments of every
fixed positive order. This is a finite-prefix smooth corollary, not a
claim that one smooth density has infinite-prefix linear growth.

## 8. What this establishes and what it does not

The posterior velocity and ALL phase-projection small-ball estimates,
even for every positive likelihood satisfying the normalized derivative
bound and at every age, do not alone pay the projected amplitude loss.
The same statement remains true with a common compact support and
smooth finite-prefix approximations. The failure is not an unbounded
velocity tail, a label chosen separately at each age, or an atomic
approximation incorrectly claimed to have all-scale spread.

This is a frozen nonproduct phase prior. It has not been realized as
an actual stable-comparable kinetic law from the prescribed product
sources. No invariant native tag, native vanishing-cost sequence, or
bounded classical solution of the target equation is constructed.
Further actual-law chronology, full receiver/current identities, or
other stronger hypotheses may still exclude this example. The exact
mathematical target in `docs/research/TARGET.md` remains unresolved.

Exact inputs: GLB `1940a0917f861d0bbc3a0d180acc9c601ddd9390`;
GGP `5bb50760e64f185783024ad102e19a0975573a0c`.

Provenance: /root/covariance_gate proposed GGP's recursive graph rounding.
Root discovered and proved the odd-m alignment, initial-cell offset,
constant color gap, and exact residual cancellation CGL7--11. This
author derived the uniform eps^(1/6) projection bound, its all-age
positive-likelihood normalization, and its convolution stability.
/root/covariance_gate independently reconstructed the alignment and
projection argument. The agents coordinated this one self-contained
authoritative note; root is independently auditing the saved version.
