# A hierarchical comb retains velocity spread on every selected band

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **HVC**, version 1.
Status: complete frozen-prior modification; independent audit requested.
It preserves uniform likelihood-conditioned velocity spread and full joint
covariance ON the selected bands, but explicitly violates an all-age KLP
premise. No actual native law is claimed.

FCA's first construction uses increasingly narrow common velocity blobs.
The modification proposed by /root encodes a velocity bin in an unresolved
spatial subparent before constructing the next comb. It does preserve
selected-band spread. A positive velocity dimension beta<min(1,sigma)
makes the spatial packing possible for every 0<sigma<2. The required
large gaps nevertheless expose the exact missing all-scale condition.

## 1. Claims and retained observation

Keep FCA's fixed sigma,kappa_0,kappa_1,H and the experiment

    Y=X+hV+S_(kappa h^(sigma+1)),
    V_c(h,kappa)=int (P_(kappa h^(sigma+1))push_h(c mu))^2
                         /(P_(kappa h^(sigma+1))push_h mu).        (HVC1)

There is one fixed smooth c(v), binary on each prior, and for every N
a smooth compact phase probability mu_N such that the amplitude gap
has N disjoint age bands I_j and total integral at least c_*N, exactly
as in FCA. All phase moments are uniformly bounded, because the same
compact box contains all supports.

In addition, fix 0<beta<min(1,sigma). For every B<infinity, there are
C_B,c_B>0 independent of N and j with the following property. If h is
in one of the N selected bands, rho=h^(1/sigma), and a positive smooth
likelihood L satisfies

    h rho |partial_x log L| +rho |partial_v log L|<=B,       (HVC2)

then its normalized tilted phase law Pi_L satisfies

    Pi_L{|V-v_0|<=epsilon rho}<=C_B epsilon^beta,
                  all v_0, 0<epsilon<=1,                  (HVC3)
    Cov_(Pi_L)(X,V)>=c_B diag((h rho)^2,rho^2).             (HVC4)

The likelihood is allowed to be the exact stable spatial observation
at either amplitude, at ANY output. Its stable score satisfies HVC2
with a structural B. Thus HVC3 is not merely a statement about an
unconditioned velocity marginal. It also permits any other likelihood
in the displayed class.

These are a velocity small-ball bound and a full joint covariance
bound. They do NOT assert a power small-ball estimate for every linear
phase projection, nor the corresponding statements at ages outside the
selected bands. Section 6 exhibits a uniform all-age violation using
a likelihood depending on velocity alone.

## 2. Exact two-stage hierarchy

Use fixed small constants r,eta,epsilon_c from FCA's periodic argument.
Choose another fixed small c_v>0. At level j require the exact relations

    R_j=c_v delta_j/h_j,
    h_j=(r R_j/c_v)^sigma,
    delta_j=h_j^(1+1/sigma)/r.                              (HVC5)

Here R_j is the length of the velocity interval associated with the
current spatial parent. All spatial parents at that level have one
common length L_(j-1), an even integer multiple M_j delta_j.
Their velocity intervals have the common length R_j, although their
centers may differ. The bit adds a global shift I=0 or 1 to velocity;
both colors have identical spatial arrangements and equal masses.

Inside each spatial parent place the M_j equally weighted spatial
grid children of width epsilon_c delta_j, as in FCA. Every one of
these children carries the SAME relative distribution on its parent
velocity interval. This distribution is specified by the subsequent
finite subdivisions. In particular the relative phase pattern in
adjacent spatial grid children differs only by translation delta_j
in X, not by a new velocity distribution.

To pass from level j to j+1, choose a large integer K_j and put

    R_(j+1)=R_j K_j^(-1/beta).                             (HVC6)

Split the parent velocity interval into K_j equally weighted narrow
subintervals of this length, with equally spaced centers. Their spacing
is D_j=R_j/K_j. Choose K_j large enough that R_(j+1)<=D_j/8.
Encode these K_j velocity choices by K_j DISJOINT spatial subparents
inside each current spatial child. Each is assigned its corresponding
velocity subinterval; each has probability 1/K_j within that child.

Define h_(j+1),delta_(j+1) by HVC5. Choose the common length L_j of
these spatial subparents to be an EVEN integer multiple of delta_(j+1),
with

    epsilon_c delta_j/(8K_j)<=L_j<=epsilon_c delta_j/(4K_j). (HVC7)

The K_j subparents fit disjointly inside the child. Such an even
multiple exists for sufficiently large K_j, because
delta_(j+1)/(delta_j/K_j)=K_j^(1-(sigma+1)/beta) tends to zero.
Moreover

    h_(j+1)/L_j <=C(h_j/delta_j)K_j^(1-sigma/beta)->0       (HVC8)

as K_j increases, since beta<sigma. Thus the next age can be made
much smaller than its new parent length, despite the extra spatial
encoding of the velocity bin. All FCA boundary, phase-sweep, and age-
separation requirements can be imposed simultaneously. The initial
R_1 is small enough that its root parent fits inside [0,1], its first
band lies below H, and the full jitter interval lies in (-1/8,1/8).

For each finite N stop after its level-N spatial grid. Inside every
last child use a smooth compact spatial bump. In its associated
velocity interval use a smooth density bounded by C/R_N and with
variance at least cR_N^2. These last velocity densities have identical
relative shape. Every phase density is a finite sum of smooth products
on compact rectangles. No infinite singular prior is needed.

Choose the fixed c(v) to be zero near the entire jitter interval around
zero and one near its translate by one. It is binary on all priors and
independent of j,N,h,kappa.

## 3. The same periodic amplitude lower bound survives

At level j, within any one spatial grid child, every descendant lies
within epsilon_c delta_j/2 of its midpoint in X and within R_j/2 of
the parent velocity center plus I. On h in I_j=[h_j,(1+eta)h_j],
collapsing both variables therefore moves the projected center by at
most

    [epsilon_c+(1+eta)c_v]delta_j/2.                       (HVC9)

The stable observation width is a fixed positive multiple of delta_j.
FCA12's L1 translation estimate makes the resulting output-law error
at each amplitude arbitrarily small by choosing epsilon_c,c_v once.
The current parent velocity center contributes a common circle shift
to the two colors. It does not change their periodic posterior potential.
Its magnitude is uniformly bounded, so the full-line wrapping error
is still controlled by C[h_j+R delta_j]/L_(j-1)+C R^(-sigma).

Every new spatial subparent is part of a previous child; all finer
modifications are included in HVC9. Hence the SAME circle Doeblin gap,
phase set h/delta_j modulo 1 in [1/3,2/3], full-tail coupling, and
potential Lipschitz estimate from FCA apply on every level. Choosing
the errors before the integers gives

    int_(I_j) [V_c(h,kappa_0)-V_c(h,kappa_1)]dh/h>=c_*>0,  (HVC10)

with constants independent of N,j. This proves the asserted unbounded
sum while retaining the common coefficient.

## 4. Uniform likelihood-conditioned velocity concentration bounds

Inside a level-j spatial grid child, the marginal velocity law on its
parent interval has the following elementary bound:

    mu_j^v([a-s,a+s])<=C min(1,(s/R_j)^beta),               (HVC11)

uniformly in the number of later subdivisions. To verify it, at a
subdivision from R to R'=R K^(-1/beta), the K equal-mass children are
equally spaced at distance R/K and have gaps at least four child
lengths after increasing K. If s>=R/K, at most C K s/R children
intersect the interval, giving C s/R<=C(s/R)^beta. If
R'<=s<R/K, at most two children intersect and their mass is at most
2/K=2(R'/R)^beta<=2(s/R)^beta. If s<R', at most one child is relevant
until the first level at which either preceding estimate applies.
Its accumulated mass is exactly the beta power of its length ratio.
There is no multiplication of constants at every level. At the final
smooth density, its C/R_N bound gives the same assertion. This proves
HVC11 with a single constant.

Fix h in I_j and a likelihood from HVC2. On ONE spatial grid child,
its support has X diameter at most epsilon_c delta_j and V diameter
at most R_j. Consequently the ratio of its largest and smallest L
values is bounded by

    exp(C_B[epsilon_c/r+c_v/r]),                           (HVC12)

uniformly in the output, parent, color, j, and N. Thus the tilted
conditional velocity law within that child satisfies HVC11 with a
fixed additional factor. Since R_j is a fixed multiple, within fixed
band factors, of rho=h^(1/sigma), its bound is C_B epsilon^beta at
radius epsilon rho. Mixing over all children, parents, and colors
preserves this UPPER probability bound. This proves HVC3.

The exact stable likelihood
L(x,v)=p_(kappa h^(sigma+1))(f-x-hv) has bounded normalized logarithmic
derivatives at the scales in HVC2. Therefore the actual posterior at
every output f is included. No pointwise Fourier-decay assertion or
unconditioned-to-conditioned shortcut is used here.

## 5. Full joint covariance, with the latent velocity correlation kept

Pair neighboring spatial grid children; M_j was chosen even. Condition
on the parent, color, and one such pair under the L-tilted law. Let
theta denote the internal relative phase state in a child. Before
tilting, its distribution is identical in the two children, and

    X=x_pair+J delta_j+xi(theta),
    V=v_parent+I+zeta(theta),      J=0,1,                  (HVC13)

with J initially fair, |xi|<=epsilon_c delta_j/2, and zeta in an
interval of length R_j. The likelihood ratio between J=0 and J=1
at the SAME theta is bounded above and below by HVC2. Hence the
conditional Bernoulli variance of J remains at least a fixed c_B.

In coordinates (X/delta_j,V/R_j), the conditional covariance given
theta therefore contributes at least diag(c_B,0). The remaining
covariance matrix of the theta-conditional mean is positive semidefinite.
Its lower-right entry is the full conditional variance of V/R_j.
That entry is bounded below: HVC11--12 imply that a sufficiently short
interval around ANY proposed mean has probability at most one half.
It is also bounded above, and the other diagonal entry is bounded
above, because this pair has bounded normalized diameter.

If C_theta is that remaining matrix, the total conditional matrix has
determinant at least c_B (C_theta)_(22)>=c'_B and bounded trace.
It is therefore at least c''_B times the identity. This argument keeps
the possible correlation of xi(theta) and zeta(theta); it does not
declare them independent or infer a hidden conditional covariance.
Total covariance after mixing the pairs, parents, and colors only
adds positive semidefinite terms. Rescaling with HVC5 proves HVC4.

## 6. The all-age likelihood premise still fails explicitly

The integers K_j may and will be chosen to increase so rapidly that
the child-to-gap ratio tends to zero much faster than the logarithm
of its inverse mass. At one chosen velocity child of level j+1, write
m_j for its total prior probability, including its bit. Its width is
R_(j+1), while its distance to every other velocity child is at least
D_j/4; choose an interior child to avoid an endpoint issue. Earlier
ancestor gaps and the other color are larger still.

Choose K_j, after all previous choices, so large that

    bar_rho_j=D_j/[16(log(1/m_j)+j)]
    satisfies bar_rho_j/R_(j+1)->infinity.                  (HVC14)

This is possible because D_j/R_(j+1)=K_j^(1/beta-1), whereas
log(1/m_j) grows only logarithmically in this new K_j. Define
bar_h_j=bar_rho_j^sigma and the positive bounded likelihood

    L_j(v)=exp(-sqrt(1+[(v-v_j)/bar_rho_j]^2)),             (HVC15)

where v_j is that child's center. It has no x derivative and satisfies
bar_rho_j |partial_v log L_j|<=1, so it belongs to the all-age class
HVC2 at age bar_h_j with B=1.

On the selected child L_j>=e^(-2) for all sufficiently large j.
Outside it, its value is at most

    exp[-D_j/(4bar_rho_j)]<=m_j^4 e^(-4j).

The normalized posterior therefore assigns probability tending to one
to a velocity interval of radius R_(j+1). That radius divided by
bar_rho_j tends to zero. No fixed C,beta_0>0 can satisfy a bound
C epsilon^beta_0 at all these intermediate ages and likelihoods.
This proves a concrete failure of the all-age velocity part of KLP,
not merely a missing verification.

The exact-scale selected-band estimates are consistent with this:
a likelihood whose allowed velocity variation is only 1/R_j cannot
isolate one of the much narrower level-j+1 bins. The intermediate
likelihood can. The large K_j needed by spatial packing creates the
very gaps used in HVC14--15. A fixed regular Cantor ratio would not
automatically fit the next spatial parent once the levels become fine.

## 7. Precise implication for the live research route

Uniform moments, selected-band likelihood-conditioned velocity spread,
and even full joint covariance do not alone repair FCA's amplitude
telescope: HVC satisfies all of them and still has the linear-in-N
loss. Conversely it does not defeat the actual KLP theorem, which has
its old-source time condition and a uniform continuum of allowed ages.
The remaining positive question is whether THAT all-scale likelihood-
conditioned spread, or an additional native current identity, prevents
the repeated information reuse. Neither CVE nor the argument here
answers that question.

Exact sources: FCA 7e13fa1d31aaa77772e11cfa9cc40552f9935a54;
CVE a4d18c94956a7f8d5facfcf7fd5c9e6c966b26a1;
KLP 8f75ec6f2ea33f0a9a7d869ed6f05f0b894397da.
The velocity-bin/spatial-subparent idea was proposed by /root. The
packing exponent beta<sigma, normalized-likelihood proof, covariance
pairing, and explicit intermediate-age failure were derived here.
