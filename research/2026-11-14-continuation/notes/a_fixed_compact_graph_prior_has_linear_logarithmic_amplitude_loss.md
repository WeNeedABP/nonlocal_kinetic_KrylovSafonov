# A fixed compact graph prior has linear logarithmic amplitude loss

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **GGP**, version 1.
Status: complete frozen-prior construction; independent audit requested.

For every stable order 0<sigma<2, one fixed compact phase prior and
one fixed smooth velocity-only binary label have a positive quadratic
posterior amplitude loss on every sufficiently small geometric age
band. Consequently their logarithmic-age amplitude integral grows
linearly in the logarithmic cutoff. This excludes the proposed
qualitative o(log cutoff) statement for arbitrary fixed compact phase
priors. The prior is nonproduct. No actual kinetic law, native source
family, or all-scale likelihood-spread premise is asserted here.

## 1. Exact statement

Fix 0<sigma<2, 0<kappa_0<kappa_1, and H>0. Let p_a be the real-line
symmetric sigma-stable probability density with Fourier transform
exp(-a |xi|^sigma). For a probability mu on R_x times R_v and a
bounded label c(x,v), set

    p_(h,kappa)(y)=int p_(kappa h^(sigma+1))(y-x-hv) dmu,
    q_(h,kappa)(y)=int c(x,v)
                         p_(kappa h^(sigma+1))(y-x-hv) dmu,
    V_mu,c(h,kappa)=int_R q_(h,kappa)^2/p_(h,kappa) dy,
    Delta_mu,c(h)=V_mu,c(h,kappa_0)-V_mu,c(h,kappa_1),
    I_mu,c(h_f,H)=int_(h_f)^H Delta_mu,c(h) dh/h.       (GGP1)

Stable data processing gives Delta>=0. There exist a compactly
supported probability mu on R^2, a single function
c in C_c^infinity(R_v;[0,1]), and constants a_*,C_* >0 such that

    I_mu,c(h_f,H)>=a_* log(H/h_f)-C_*
                    for every 0<h_f<H.               (GGP2)

The label takes exactly the values 0 and 1 on the support of mu,
each with probability 1/2. The same mu and c are used for every
h_f, h, and kappa. In particular

    liminf_(h_f downarrow 0)
       I_mu,c(h_f,H)/log(H/h_f)>0.                    (GGP3)

The proof uses the independently reconstructed one-step lemma GLB,
`geometric_graph_rounding_has_a_uniform_two_comb_age_band.md`,
exact version-1 blob
`1940a0917f861d0bbc3a0d180acc9c601ddd9390`.
GLB retains the full shared posterior denominator, the old-parent
image gaps, and all stable tails. Sections 2--5 below verify every
one-step hypothesis, pass to one fixed graph limit, and pass from
the circle to the real line.

## 2. One uniformly convergent recursive graph

Choose an integer b>=2, sufficiently large as specified below, and put

    beta=1+1/sigma,
    delta_n=b^(-n),
    h_n=delta_n^(1/beta)=r^n,
    r=b^(-1/beta)=b^(-sigma/(sigma+1)),
    rho_n=delta_n/h_n=r^(n/sigma).                    (GGP4)

Thus delta_n=h_n^beta, delta_n^(-1) is an integer,
delta_n/delta_(n-1)=1/b=r^beta, and h_n/h_(n-1)=r.
The integer grid condition is valid for every real sigma in (0,2).

For i=0,1 let theta_0=0, theta_1=1/2 and V_i^0(x)=i on R. Define

    Q_(delta,theta)(z)
       =delta [floor(z/delta-theta+1/2)+theta],
    R_i^n(x)=Q_(delta_n,theta_i)(x+h_n V_i^(n-1)(x)),
    V_i^n(x)=[R_i^n(x)-x]/h_n.                       (GGP5)

Use the displayed right-continuous rounding convention at ties.
The nearest-grid error gives

    ||V_i^n-V_i^(n-1)||_infinity<=rho_n/2.            (GGP6)

Choose b large enough that

    rho_1/[2(1-r^(1/sigma))]<=1/16.                  (GGP7)

Then V_i^n converges uniformly on R to a bounded Borel function V_i,
and, for every n>=0,

    |V_0^n|, |V_0|<=1/16,
    |V_1^n-1|, |V_1-1|<=1/16,
    ||V_i-V_i^n||_infinity
       <=rho_n r^(1/sigma)/[2(1-r^(1/sigma))].        (GGP8)

All these functions are one-periodic. Indeed the initial velocities
are periodic; if V_i^(n-1) is periodic, its pre-round map increases
by exactly 1 under x to x+1, and Q also increases by 1 because
delta_n^(-1) is an integer. Thus R_i^n is a degree-one lift and
V_i^n is periodic. Uniform convergence preserves periodicity.

Let X be uniform on [0,1), let I be an independent fair bit, and set

    V=V_I(X),
    mu=Law(X,V).                                    (GGP9)

Choose one smooth compactly supported function c(v) in [0,1] which
is 0 on [-1/8,1/8] and 1 on [7/8,9/8]. Then c(V_i(x))=i and also
c(V_i^n(x))=i for every n. The support of mu is contained in
[0,1] times [-1/16,17/16], hence is compact. The graph may be
discontinuous; no regularity of this frozen prior is required.

## 3. Exact verification of the old-parent hypotheses

Every R_i^n is nondecreasing. This is immediate at n=1. For n>=2,

    x+h_n V_i^(n-1)(x)
         =(1-r)x+r R_i^(n-1)(x),                    (GGP10)

which is increasing with positive jumps when R_i^(n-1) is
nondecreasing. Nearest-grid rounding is nondecreasing as well.
On each constant interval of R_i^(n-1), with its lifted value C_i,

    V_i^(n-1)(x)=-x/h_(n-1)+C_i/h_(n-1).            (GGP11)

Its jumps are nonnegative. Periodicity and the slope give total
jump variation 1/h_(n-1) per period.

There are at most delta_(n-1)^(-1)+1 nonempty old constant intervals
in one period, with the possible additional one caused only by
cutting the period at a point inside an interval. Indeed R_i^(n-1)
is a monotone degree-one step map taking values on one shifted
delta_(n-1) grid. A value can occur on at most one interval, and
there are at most that many values in its one-period range. Skipped
grid values produce no interval and do not worsen the bound. Thus
the GLB parent-count hypothesis holds with a fixed C_par, say 3.

The uniform velocity bounds in GLB hold with eta_v=1/16 by GGP8.
For every n>=2, equations GGP4--5 therefore realize GLB exactly,
with v_i=V_i^(n-1) and w_i=V_i^n. There is no assumption that the
old parents have equal lengths or that their boundaries align with
the new grid. GLB's endpoint comparison pays their truncated cells.

Fix once and for all 0<epsilon_0<epsilon_1<1/20 and define

    B_n=[(1-epsilon_1)h_n,(1-epsilon_0)h_n].          (GGP12)

GLB supplies constants c_band>0 and r_*>0, independent of n, such
that, for sufficiently small r and all sufficiently large n,

    int_(B_n) Delta_circle,n(h) dh/h>=c_band.         (GGP13)

Here Delta_circle,n is computed from the fair graph (X,V_I^n(X))
with the fixed label c, and full stable output reduced modulo 1.
The dependence of GLB's circle constants on epsilon_0,epsilon_1,
sigma,kappa_0,kappa_1,C_par is fixed before b is made large.

For clarity, the decisive geometry in GLB is the following. At
h=(1-epsilon)h_n, both local color combs have period
delta_n(1-r+r epsilon)/(1-r), tooth width
epsilon delta_n/(1-r), and mean density 1/(1-r+r epsilon).
On blocks of epsilon-length K rho_n their old parent pair remains
fixed away from output strips of length O(K/b). Its relative phase
has a fixed sign derivative comparable to 1/rho_n. A positive
fraction of each block therefore has separated color phases.
The absolute global density comparison pays
O(r+R/b+R^(-sigma)) at EACH amplitude before using that circle gap.
This is why neither microscopic parent lengths nor signed discarded
potential densities invalidate GGP13.

## 4. The same positive bands for one limiting prior

The full stable translation estimate is

    ||p_a(.-e)-p_a||_1
       <=C_sigma min(1,|e|/a^(1/sigma)).             (GGP14)

It follows, for example, by the scaling of p_a and the finite L1
norm of the derivative of the smooth stable density p_1. Applying
the estimate before mixing over X and I is legitimate. Periodizing
can only decrease L1 distance.

For h in B_n, GGP8 gives

    |h(V_i-V_i^n)|<=C delta_n r^(1/sigma),
    (kappa h^(sigma+1))^(1/sigma) asymp delta_n,      (GGP15)

uniformly for kappa in {kappa_0,kappa_1}. The comparison constant
is uniform as r becomes small, say r<=1/4. Consequently each
colored output density for the limit and for the nth graph differs
in L1 by at most C r^(1/sigma).

For nonnegative colored densities a,b, the perspective
F(a,b)=b^2/(a+b), with F(0,0)=0, satisfies

    |F(a,b)-F(a',b')|<=|a-a'|+|b-b'|.               (GGP16)

This follows from |partial_a F|<=1 and 0<=partial_b F<=1
in the positive quadrant and continuity at its boundary. Therefore
the full posterior potential, including the denominator, changes
by at most C r^(1/sigma) at either amplitude. The dh/h length of
B_n is a fixed positive constant. Making b larger if necessary
preserves GLB's hypotheses and gives, for all sufficiently large n,

    int_(B_n) Delta_circle,limit(h) dh/h
                                                   >=c_band/2. (GGP17)

This passage uses a single uniformly convergent sequence and its
one fixed limiting probability GGP9. No prior or label is selected
as a function of the lower cutoff.

## 5. Full real-line outputs and logarithmic growth

The real-line construction uses X uniform on [0,1), exactly as in
GGP9. Its output reduced modulo 1 is precisely the circle output
in GGP17 because the limiting velocities are periodic. Write
Y=X+hV+S_(kappa h^(sigma+1)). Since |V|<=2, for sufficiently small
h the event

    X in [3h,1-3h],       |S_(kappa h^(sigma+1))|<=h

implies Y in [0,1]. The full stable tail estimate gives

    P(Y notin [0,1])<=6h+C kappa h^(sigma+1) h^(-sigma)
                     <=C h.                        (GGP18)

This includes every tail of the real stable law. Couple Y with
its representative Y mod1 in [0,1). The two colored laws differ
in total L1 by at most 2P(Y notin [0,1]), so GGP16 yields

    |V_real(h,kappa)-V_circle(h,kappa)|<=C h.         (GGP19)

At both amplitudes this gives a band error O(h_n). In particular,
enlarging the starting index n_0 if necessary, GGP17 implies

    int_(B_n) Delta_mu,c(h) dh/h>=c_band/4
                         for every n>=n_0.          (GGP20)

Choose n_0 also so that B_n lies below H. The bands B_n are
disjoint once r<1/4. For any cutoff h_f, the number of complete
bands with n>=n_0 contained in [h_f,H] is at least

    log(H/h_f)/|log r|-C_(H,n_0,epsilon_0,epsilon_1). (GGP21)

The exact global amplitude gap is nonnegative at every age, so
the rest of [h_f,H] can now be omitted without a signed-density
issue: this is omission of whole nonnegative channel gaps, after
the complete pointwise-channel proof. Summing GGP20 proves GGP2
with a_*=c_band/(4|log r|), after increasing C_* if needed.

## 6. Smooth finite-prefix corollary

The same singular prior also gives a sequence of smooth compact
phase densities exhibiting arbitrarily many of these geometric
bands with the SAME smooth velocity label and a common compact
support. This is a finite-prefix corollary, not a claim of one
smooth prior with infinite-prefix linear growth.

Convolve mu in (x,v) with a nonnegative compactly supported smooth
probability at radius eta_N. For eta_N sufficiently small the
velocity supports stay inside the two plateaus of c, so the label
remains exactly the original bit. The focal output displacement
under the natural coupling is at most eta_N(1+h). For all ages
above the left endpoint h_min of B_(n_0+N-1), GGP14 and GGP16 give

    int_(h_min)^H |Delta_mu_eta,c(h)-Delta_mu,c(h)| dh/h
       <=C_(H,sigma,kappa_0,kappa_1)
                         eta_N h_min^(-beta).       (GGP22)

Choose eta_N so that this is at most c_band/8. The smooth density
then has total amplitude loss at least c_band N/4-c_band/8 on
that finite prefix. Its support is contained in one fixed compact
set, and all its phase moments are uniformly bounded. There is
no assertion of uniform smooth-density derivative bounds.

## 7. Scope, relation to earlier results, and provenance

GGP strengthens the unrestricted frozen-prior obstruction in FCA:
the earlier product-comb family forced very sparse logarithmic
age bands, whereas the recursive nonproduct velocity graph here
keeps a positive band contribution at every geometric scale in
one fixed prior. The bit is a single smooth function of velocity,
not a different coefficient at each age or amplitude.

SAC, SMT, SAT, and SCT concern a fixed strongly separated
self-similar PRODUCT prior. Their positive bounded or sublinear
budgets are not contradicted. The spatial marginal in GGP is even
uniform, but its velocity is correlated with its fine spatial
rounding. Arbitrary compact phase priors therefore cannot replace
the product hypothesis in those conclusions without additional
structure.

Whether this particular graph prior satisfies all-age likelihood
spread of the kind proved for actual native source populations is
OPEN here. No such premise is used or claimed. The construction
does not construct an admissible kinetic law, does not establish
a native low-cost failure sequence, and does not refute the exact
Holder target in `docs/research/TARGET.md`. It rules out only the
unqualified frozen-prior amplitude assertion GGP3 would contradict.

This author proposed the recursive graph rounding and the compact
limit construction. Root identified and checked the favorable
side h=(1-epsilon)h_n, the local tooth spacing, and the need to
pay every signed discarded output contribution. The author of
GLB, /root/independent_route, supplied the rigorous short-block
phase sweep and the global full-denominator density comparison.
The complete construction depends on those explicitly cited
arguments; it is not based on numerical evidence.
