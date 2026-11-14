# A fixed coefficient can have unbounded projected amplitude loss across ages

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **FCA**, version 1.
Status: complete finite smooth frozen-prior countercalibration; independent
audit requested. This is not an actual positive-age native-law construction
and is not a counterexample to the target Hölder estimate.

The question here was whether fixing the coefficient label repairs an
age-averaged amplitude telescope for the spatial projection X+hV. It does
not for arbitrary phase priors. A spatial comb with successively much
finer grids can reuse the SAME velocity bit on every scale. The extra
age averaging does not remove the resulting amplitude losses.

## 1. Exact statement and convention

Fix 0<sigma<2, 0<kappa_0<kappa_1, and H>0. Work in one spatial and
one velocity dimension. Let p_a be the symmetric stable probability
density with Fourier transform exp(-a|xi|^sigma), and write P_a for
convolution with p_a. For a finite positive phase measure mu and one
bounded FIXED coefficient c(x,v), put

    p_(h,kappa)=P_(kappa h^(sigma+1)) (push_h mu),
    q_(h,kappa)=P_(kappa h^(sigma+1)) (push_h(c mu)),
    push_h(x,v)=x+h v,
    V_mu,c(h,kappa)=int_R q_(h,kappa)^2/p_(h,kappa) dy.       (FCA1)

The quotient is set to zero on a zero denominator. The stable density
is positive whenever mu is nonzero. At each FIXED h, increasing kappa
is an additional common stable convolution, so the amplitude gap is
nonnegative by the quadratic perspective inequality.

There are a fixed smooth c:R-> [0,1], fixed compact phase box K, and
C_*>0 depending only on sigma,kappa_0,kappa_1, such that for every
integer N>=1 there is a C_c^infinity probability density mu_N supported
in K with

    c(v) in {0,1} mu_N-almost everywhere,
    int c dmu_N=1/2,
    0<=V_mu_N,c(h,kappa)<=1/2,                              (FCA2)

and

    int_0^H [V_mu_N,c(h,kappa_0)-V_mu_N,c(h,kappa_1)] dh/h
                                                       >=C_* N. (FCA3)

The lower bound already holds on N disjoint compact age intervals.
All priors have finite second moments and smooth compact support.
The coefficient c is independent of h,kappa, and N. Thus no universal
bound C mu(1) holds for the unrestricted frozen-prior assertion in FCA1,
even with a single fixed binary coefficient on the prior.

Replacing c by c_0+c_1 c, with fixed c_1>0, multiplies the amplitude
gap by c_1^2: the constant and linear terms in the square have identical
mass at both amplitudes. The countercalibration therefore also uses a
fixed coefficient with any prescribed nontrivial positive bounded range.

## 2. A uniform positive gap for a periodic translated comb

Let Pi_a be the stable probability kernel on the unit circle:

    Pi_a(y)=sum_(m in Z) p_a(y+m),
    Fourier_n(Pi_a)=exp(-a |2 pi n|^sigma).                    (FCA4)

It is smooth and strictly positive for a>0. Fix once r>0 and
0<eta<1/2. For u in [1,1+eta], set

    a_i(u)=kappa_i r^sigma u^(sigma+1),  i=0,1.

Consider equally likely bits I=0,1 whose circle observations have
densities Pi_(a_i)(y) and Pi_(a_i)(y-theta). Let V_circ(a,theta)
be the quadratic posterior potential of I. Then, uniformly for
u in [1,1+eta] and theta in [1/3,2/3],

    V_circ(a_0(u),theta)-V_circ(a_1(u),theta)>=c_0>0.          (FCA5)

Here is a quantitative proof, not an appeal to a generic strictness
claim. Write a_max=kappa_0 r^sigma(1+eta)^(sigma+1), and define

    M_*=max_(a in [kappa_0 r^sigma,a_max], y in circle) Pi_a(y),
    m_*=min_(b in [(kappa_1-kappa_0)r^sigma,
                   (kappa_1-kappa_0)r^sigma(1+eta)^(sigma+1)],
                y in circle) Pi_b(y)>0.                    (FCA6)

The added circle convolution has a uniform component of mass at least
m_*. Revealing the mixture component to the observer only increases
quadratic posterior information. On its uniform component the bit
potential is 1/4; on its other component data processing bounds the
potential by the fine one. Consequently

    V_circ(a_0,theta)-V_circ(a_1,theta)
                         >=m_* [V_circ(a_0,theta)-1/4].     (FCA7)

For the centered bit 2I-1, its signed output density is
q=(Pi_a(y-theta)-Pi_a(y))/2 and the total output density is
p=(Pi_a(y-theta)+Pi_a(y))/2<=M_*. Parseval applied only to the two
first Fourier modes yields

    int q^2/p >= M_*^(-1)int q^2
               >=(2/M_*)sin^2(pi theta)exp(-2a|2pi|^sigma).

The centered-bit potential is four times V_circ-1/4. Thus one valid
choice in FCA5 is

    c_0=(3m_*/(8M_*)) exp(-2a_max |2pi|^sigma)>0.             (FCA8)

This positive constant is fixed before N or any comb scale is chosen.

## 3. A finite nested comb and its scale separation

Start with one parent interval of length L_0=1, inside [0,1]. Choose
a fixed small child proportion 0<epsilon_c<1/4, to be fixed by the
error budget below. At level j, every parent has the same length
L_(j-1). Choose an integer M_j>=2, put

    delta_j=L_(j-1)/M_j,
    L_j=epsilon_c delta_j,
    h_j=(r delta_j)^(sigma/(sigma+1)),
    I_j=[h_j,(1+eta)h_j].                                  (FCA9)

Place M_j child intervals of length L_j at the equally spaced cell
centers of the parent. Give the children equal fractions of its mass.
All parents and all children are disjoint. The child midpoint offset
is delta_j/2; it has no effect on the posterior calculation.

Each M_j is taken sufficiently large that the following finite list
of requirements holds:

    (1+eta)h_1<H,
    (1+eta)h_j<h_(j-1)/2                       (j>=2),
    delta_j/h_j <= eta/12,
    [(1+eta)h_j+(R+1)delta_j]/L_(j-1) <=epsilon_b.             (FCA10)

Here the fixed R and epsilon_b are chosen below. These requirements
are possible: with L_(j-1) fixed, increasing M_j sends delta_j and
h_j to zero, sends delta_j/h_j to zero, and sends h_j/L_(j-1) to zero.
The construction uses only finitely many integers for each finite N.
There is no assertion of a uniform bound on their sizes or on the
number of leaves. In particular it is legitimate to require
delta_j << h_j << L_(j-1) at every level.

After level N, put an equal-mass smooth probability bump inside each
leaf, supported within that leaf. Denote the resulting smooth compact
spatial probability by mu_N^x. At every earlier level j, collapsing
each descendant of a child to that child's midpoint moves X by at
most L_j/2 and gives exactly the uniform level-j grid inside every
parent. This follows from the equal subdivision masses, independently
of the number or geometry of later levels.

Initially keep the velocity exactly V=I, with equally likely bits
independent of X. Thus the two colors have the SAME spatial comb.
Their actual projected positions are X and X+h.

## 4. Full-line to wrapped-parent comparison, with every stable tail

Fix j and h in I_j, and first collapse all deeper descendants to the
level-j grid as above. Set

    a=kappa h^(sigma+1),
    a^(1/sigma) in [kappa_0^(1/sigma) r delta_j,
       kappa_1^(1/sigma) r(1+eta)^(1+1/sigma)delta_j].         (FCA11)

Stable translation in L1 gives

    ||p_a(.-e)-p_a||_1 <= C_sigma min(1, |e|/a^(1/sigma)).   (FCA12)

It follows directly by integrating the derivative along the segment;
the stable scaling and integrability of the derivative supply its
constant. Collapsing descendants therefore changes the joint law
of (I,Y) in L1 by at most C epsilon_c, uniformly in j,N,h,kappa in
the displayed ranges. The constant here may depend on the fixed
r,kappa_0,sigma. No coefficient or observation law has been modified.

For the collapsed experiment, wrap Y modulo the length L_(j-1) of
its own parent, returning it to that parent interval. This is only a
comparison experiment. Its output identifies the parent because the
parent intervals are disjoint. Couple it with the full unwrapped
stable observation using the same bit, grid index, and stable noise.
They coincide whenever the latter stays inside its parent.

The full stable tail, uniformly in FCA11, obeys

    P(|stable noise|>R delta_j)<=C R^(-sigma),              R>=1,  (FCA13)

with the fixed scale constants absorbed in C. On the complement,
the displacement has magnitude at most h+R delta_j. Among M_j equally
spaced cell centers, at most a fraction
C[h+(R+1)delta_j]/L_(j-1) can leave their parent. Hence the coupling
error probability is bounded by

    C{[h+(R+1)delta_j]/L_(j-1)+R^(-sigma)}.                 (FCA14)

This bound is uniform over all parents and their masses. In particular
it pays noise that jumps over more than one parent; no stable tail is
discarded. Inter-parent ambiguity is included in exactly the same
coupling event. A separate unsupported parent-identification assertion
is unnecessary.

Within a wrapped parent, the uniform grid followed by wrapped stable
noise has density

    (1/L_(j-1)) Pi_(a/delta_j^sigma)
       ((y-left(parent))/delta_j-1/2-I h/delta_j).            (FCA15)

This follows either by summing the translated kernels or by the
Fourier coefficients of a uniform grid on a circle of length
M_j delta_j. Because each parent consists of M_j identical periods,
and the parent intervals are disjoint, positive homogeneity of q^2/p
shows that the COMPLETE wrapped potential, summed over every parent,
is exactly

    V_circ(kappa r^sigma(h/h_j)^(sigma+1),
                                      h/delta_j modulo 1). (FCA16)

There is no posterior denominator approximation in FCA16. Each
parent's mass multiplies the same potential and these masses sum to one.

For binary joint output densities, the map
(p_0,p_1)->p_1^2/(p_0+p_1) has both partial derivatives of absolute
value at most one on the nonnegative quadrant. Thus

    |V(p_0,p_1)-V(q_0,q_1)|
                  <=||p_0-q_0||_1+||p_1-q_1||_1.           (FCA17)

A coupling failure of probability e costs at most 2e in this L1 norm.
First choose epsilon_c small; then choose R large; then choose
epsilon_b small in FCA10. Equations FCA12--14 and FCA17 make the
error at EACH amplitude less than c_0/8, uniformly on all N bands.
All these constants are selected before the integers M_j.

## 5. A positive logarithmic contribution on every band

The phase theta=h/delta_j traverses many unit periods on I_j. The
subset with theta modulo 1 in [1/3,2/3] has Lebesgue length at least

    eta h_j/3-2delta_j >= eta h_j/6,                       (FCA18)

after the harmless strengthening delta_j/h_j<=eta/12 already allowed
in FCA10. On this subset FCA5 and the two amplitude comparison errors
give an ACTUAL full-line gap at least c_0/2. The actual gap is
nonnegative on the rest of the band. Consequently

    int_(I_j) [V(h,kappa_0)-V(h,kappa_1)]dh/h
                           >=c_0 eta/[12(1+eta)].          (FCA19)

The bands are disjoint and lie in (0,H). Summing FCA19 gives FCA3
for the compact spatial comb with the two velocity atoms.

## 6. Finite smooth phase priors and a coefficient fixed for all N

Replace each velocity atom i=0,1 by a smooth probability bump
supported in |v-i|<epsilon_v,N. At every h in I_j this additional
displacement is at most h epsilon_v,N. Since N is finite, choose
epsilon_v,N>0 so small that

    epsilon_v,N<1/8,
    max_(j<=N) (1+eta)h_j epsilon_v,N/delta_j

is below the remaining FCA12/FCA17 error budget. This changes the
potential at each amplitude by less than, for example, c_0/16.
By choosing the previous errors slightly smaller once, FCA19 continues
with a fixed positive constant, say c_0 eta/[24(1+eta)].

Let c(v) be one fixed smooth function between zero and one, equal to
zero on [-1/4,1/4] and one on [3/4,5/4]. All velocity bumps fit in
these plateaus. The final prior is

    mu_N(dx,dv)=(1/2)mu_N^x(dx)
                [psi_(epsilon_v,N)(v)+psi_(epsilon_v,N)(v-1)]dv.  (FCA20)

It is a finite sum of smooth compactly supported phase densities;
its mass is one, its phase support is contained in the same fixed
box, and c(v) is precisely the immutable binary color on its support.
The coefficient is not adapted to age or amplitude. Formula FCA20
completes the finite smooth construction claimed in section 1.

## 7. Why a single affine phase prior does satisfy a uniform bound

This positive special case explains why a pairwise crossing count
does not settle the mixture question. If mu is supported on
X=x_0-t_0 V, with arbitrary velocity measure and arbitrary fixed
bounded c on that line, then for h!=t_0 an invertible output scaling
reduces FCA1 to a single stable channel at age

    A(h)=h^(sigma+1)/|h-t_0|^sigma.                       (FCA21)

Write J(a) for its quadratic posterior potential. It is decreasing
in a and bounded between zero and ||c||_infinity^2 mu(1). For every
0<kappa_0<kappa_1, Stieltjes Fubini gives the exact telescope bound

    int_0^infinity [J(kappa_0 a)-J(kappa_1 a)]da/a
       =log(kappa_1/kappa_0)[J(0+)-J(infinity)]
       <=log(kappa_1/kappa_0)||c||_infinity^2 mu(1).         (FCA22)

If t_0<=0, dlog A/dlog h lies between 1 and sigma+1, so FCA22 pays
the whole age integral. If t_0>0, remove the finite interval
[t_0/2,2(sigma+1)t_0]. Its logarithmic length is log(4(sigma+1)),
and the integrand is bounded. On the lower remaining interval the
logarithmic derivative has magnitude at least one. On the upper
remaining interval it is at least one half. Change variables to A
there and use FCA22. This proves a uniform affine-prior bound.
It includes every two-atom prior in one phase dimension, except
the trivial equal-velocity case, which is a direct monotone telescope.

For an equally weighted two-atom binary prior and sigma=1, one can
also integrate the Cauchy formula directly. If DeltaX,DeltaV denote
the atom differences, its Bayes risk is

    R(h,kappa)=1/[4 sqrt(1+(DeltaX+hDeltaV)^2/(4kappa^2h^4))],
    V(h,kappa)=1/2-R(h,kappa).                           (FCA23)

The comb in sections 3--6 is a mixture of many such line bundles.
Their posterior denominators are shared. Ignoring this denominator
or summing affine estimates with a spurious pair-mass normalization
would contradict FCA3. The common periodic posterior in FCA16 is
the exact place where the same color is reused at every level.

## 8. Scope, provenance, and diagnostic record

KJN, exact blob 0bc93e4f9a16932038df04ae60c83b05b8ee289b, changes
its truncated covariance label with age. Its actual forward-law
construction does not prove FCA3. KJC, exact blob
d04166987096e25f7355897635a806a557d066f1, controls that particular
family after adding a coarse velocity observation. Both exact files
were read for this probe. FCA concerns a different spatial-only
experiment and a fixed label. No extra velocity observation is present.

The finite deterministic diagnostic preceding this construction is
preserved in `amplitude_gap_discrete_probe.py`, with its complete
output in `amplitude_gap_discrete_probe_results.json` and a doubled-
quadrature check in `amplitude_gap_discrete_probe_refinement.json`.
It uses sigma=1, kappa=(1,2), Cauchy Gauss--Legendre quadrature, the
recorded seed, and a finite eigenvector/random-start binary coordinate
search. It is evidence about those listed finite priors only, not a
certified optimization or numerical proof. Its random, grid, parabolic,
and modest digit priors showed no growth; they do not include the
widely separated, highly populated comb levels proved above.
The proof FCA3 is analytic and does not rely on that numerical output.

The original question was proposed by /root. The comb mechanism,
wrapped comparison, and finite smooth construction were derived here;
/root independently checked the periodic-phase and fine-descendant
outline before this file was written. An exact independent audit of
the completed proof is requested.

FCA3 excludes a universal frozen-prior quadratic-information Carleson
bound of the proposed form. In Hilbert-space terms, under the common
fine/coarse stable coupling, the age-indexed differences
E[c|Y_fine]-E[c|Y_coarse] do not have a uniform Bessel bound for all
phase priors. Any decision-tree argument must use an additional
assumption: the same smooth velocity bit already violates that
unqualified bound on these finite priors.

No actual positive-age kinetic evolution with uniform stable bounds
is supplied by this construction. Its increasingly fine comb may be
destroyed by such evolution, and it has neither the native synchronized
future reward nor the genuine source history. The result therefore
does not settle the target or exclude a native time-averaged replacement.
