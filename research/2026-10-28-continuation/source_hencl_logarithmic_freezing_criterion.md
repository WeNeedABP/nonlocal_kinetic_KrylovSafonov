# A logarithmic escape-cell criterion for the Hencl countertest

Date: 2026-10-28. Author: /root/l1_countertest.
Status: proved conditional criterion; its geometric summability premise
has NOT been established for HTC/HBP. No SCL budget is claimed for the
current Hencl diagnostic without that premise.

## HLC1. An abstract freezing criterion

Work on a bounded physical spacetime rectangle U in R^2. Suppose two
finite positive occupations nu_i have disjoint Borel carriers of the
following form. There are disjoint measurable frozen sets C_j whose
union carries nu_0+nu_1; a fixed parity of j carries color zero and the
other parity carries color one. Boundary sets of zero occupation may
be discarded throughout.

After stage j let A_j be the still-active set. It is a disjoint union
of bounded open convex polygonal cells E in a countable family E_j,
with at most a fixed finite number of sides. Every later frozen set
C_l, l>j, lies in A_j, and every E in E_j is disjoint from C_j. A point
z frozen at stage n therefore lies in one cell E_j(z) for every j<n.

Let rho be the density of nu_0+nu_1. If

    B_log=sum_j sum_{E in E_j}
       integral_E rho(z) log_+(1/dist(z,partial E)) dz < infinity,
                                                               (HLC1.1)

then EVERY opposite-color subcoupling gamma of nu_0,nu_1 supported on
equal physical times satisfies

    integral log_+(1/|x-y|) dgamma(t,x,y)<=B_log.     (HLC1.2)

Proof. Define, at a point z in C_n,

    Phi(z)=sum_{j<n} log_+(1/dist(z,partial E_j(z))).

Tonelli gives integral Phi d(nu_0+nu_1)=B_log. If opposite-colored
points z=(t,x), z'=(t,y) freeze at stages n<m, then z' lies in
E_n(z') while z lies outside that cell. Hence

    |x-y|=|z-z'|>=dist(z',partial E_n(z')),

so log_+(1/|x-y|)<=Phi(z'). Reversing the roles handles m<n. Equal
stages cannot have opposite colors. Thus the cost is bounded by
Phi(z)+Phi(z') everywhere off the discarded carrier-null sets.
Subcoupling domination proves (HLC1.2). This is the ALL-subcouplings
bound, not merely a product-coupling estimate.

## HLC2. A sufficient geometric budget using p>1

Suppose, for some p>1 and a uniform constant C_*, each escape cell has
a matrix A_E and satisfies the future-derivative estimate

    ||rho||_{Lp(E)}<=C_* |A_E| |E|^(1/p).            (HLC2.1)

For HTC with a bounded rank profile, this is the natural estimate from
the remaining alternating construction inside an affine escape cell:
future paired-matrix estimates have the same uniform constants after
conditioning on that cell. It must be retained for the chosen geometric
refinement, rather than inferred from a global Lp norm alone.

Write r_E for the inradius of E. For bounded convex planar cells, the
boundary strip of width delta<=r_E occupies at most C delta/r_E of the
cell area. One proof contracts the cell about an inball center by the
factor 1-delta/r_E; the contracted cell lies outside that strip. Layer
cake then gives, for every finite q,

    ||log_+(1/dist(.,partial E))||_{Lq(E)}
       <=C_q |E|^(1/q) [1+log_+(1/r_E)].             (HLC2.2)

Holder's inequality shows that the explicit budget

    sum_j sum_{E in E_j}
       |A_E| |E| [1+log_+(1/r_E)] < infinity         (HLC2.3)

implies (HLC1.1). Thus a logarithmic inradius moment of the escape-cell
geometry is sufficient to add SCL's spatial logarithmic budget to a
Hencl diagnostic. The positive Cauchy/Gaussian profiles can be handled
by the corresponding summable output-tile weights, exactly as in HFS.

## HLC3. The unproved geometry is now explicit

HTC's ordinary Lp estimate does not imply (HLC2.3). Its inner escape
fractions obey q_k<=1/(L k^2), but a naive packing with logarithmic cell
diameter proportional to k would already produce the divergent series
sum_k q_k k. The current existence proof permits arbitrarily small
diamonds and has not bounded this cost.

There is a concrete reason to investigate a more economical packing.
For the original constant-parent-width choice,

    w_k=(k+1)/(L k^2-1),
    w_(k-1) s'_(k-1)=1/[L(k-1)],

so the new-to-previous-inner aspect ratio equals

    L(k^2-1)/(L k^2-1)=1-O(k^(-2)).

A central child with height ratio 1-O(1/k) therefore fits and can
occupy 1-O(1/k) of the parent inner diamond. Polynomially shrinking
heights suffice for the inner homeomorphism limit. An efficient packing
of the remaining wedges might then give mean logarithmic scale growth
O((log k)^2), which is summable against k^(-2).

That last entropy-packing estimate has not been proved here. Moreover
HBP's rank-weighted BV refinement imposes eta_D<=epsilon_(j,k) r_D/C_P,
so it requires its own compatible packing analysis. Until both the
escape-cell logarithmic budget and its compatibility with HBP are
verified, the Hencl example must NOT be advertised as satisfying SCL
or the resulting Dini posterior bounds. HLC isolates a precise next
construction obligation without assuming it away.
