# The narrow-cap selector can retain arbitrarily many microscopic row features

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact finite construction, author reconstructed; independent audit
requested. This tests raw coefficient-factor complexity under the new
common-field selector. No ancient PDE or actual tagged law is constructed.

Dependencies: the explicit SSN formula in
`current_saturated_selector_narrow_caps.md`, frozen
bf8d3eeedd4af68b9520c275a3cb1a452ccefc33. Everything else is proved here.

## LSF1. Statement

Fix d>=1 and 0<sigma<2. For arbitrarily large powers of two N and every
sufficiently small alpha there is one bounded continuous field U_alpha,N
on phase space with:

1. Exact global modulus
   `|U(z)-U(z')| <= (|v-v'|+|x-x'|^(1/(1+sigma)))^alpha`.
2. Same-velocity spatial anchors U(0,0)=0 and U(e1,0)=1.
3. Range contained in [-C alpha,1], and pointwise full velocity curvature

       sup_z int |D_w U(z)| |w|^(-d-sigma)dw <= C alpha,

   with C independent of N and alpha.
4. Its NCF repaired field G has that same O(alpha) full-curvature bound
   on BOTH complete velocity planes x=0 and x=e1, and on open spatial
   neighborhoods of those planes. On each such branch it is an affine
   function of U, so this assertion includes every receiving mark.
5. At a fixed physical time, its SSN common coefficient q has 2N state
   samples and N nonzero mark samples whose matrix is exactly

       [ m J + a H_N ]
       [ m J - a H_N ],                                  (LSF1.1)

   where H_N is a Hadamard matrix, H_N^T H_N=N Id. The identities persist
   on open neighborhoods of each sampled state and mark.

Consequently every bounded Hilbert factorization q(z,w)=<b(z),c(w)>
valid on these samples satisfies

       sup_z ||b(z)|| sup_w ||c(w)|| >= a sqrt(N).         (LSF1.2)

The same conclusion holds for an almost-everywhere factorization on the
open sample patches, by selecting good points in those patches. Thus the
new pointwise curvature bound and exact common-state selector do not by
themselves give a uniform raw Hilbert-factor cost.

The theorem does NOT assert a corresponding obstruction for the
scale-selected PASSIVE ACTION in SPA, or for an integrated actual-law
coefficient current. Its state samples need not carry actual occupation.

## LSF2. A uniformly bounded first-order profile

Choose

       max(1,sigma)<beta<2.

Let positive frequencies eta_n grow sufficiently rapidly, as quantified
below, and set on R

       P_N(v)=sum_(n=1)^N eta_n^(-beta) cos(eta_n v).

Choose eta_1 sufficiently large and all later ratios sufficiently large.
Then, uniformly in N,

       osc(P_N)<=1/2,        ||P_N'||_infinity<=1/2.       (LSF2.1)

Indeed these are bounded by 2 sum eta_n^-beta and
sum eta_n^(1-beta). The sums converge geometrically once each ratio is
at least a fixed number greater than one. Every P_N is smooth.

The elementary second-difference bound gives

       sup_v int_R |D_w P_N(v)| |w|^(-1-sigma)dw
          <=C_sigma sum_(n<=N) eta_n^(sigma-beta)<=C.     (LSF2.2)

For example each summand is bounded by
`4 eta_n^-beta min(1,eta_n^2 w^2)` before integration. The same statement
in R^d for P_N(v1) follows by integrating the transverse mark variables;
the resulting one-dimensional kernel is a fixed multiple of
|w1|^(-1-sigma). All constants can be chosen uniformly in N. By enlarging
eta_1 the bounds in (LSF2.1)--(LSF2.2) can even be made arbitrarily small.

## LSF3. Each microscopic band independently controls its selector

Take the sampled marks

       w_n=(pi/eta_n)e1.

The nth summand has exact second difference

       -4 eta_n^-beta cos(eta_n v1).

The coarser terms have combined absolute error at most

       pi^2 eta_n^-2 sum_(j<n) eta_j^(2-beta),

and the finer terms have combined error at most

       4 sum_(j>n) eta_j^-beta.

Choose the sequence recursively so that for every n

       pi^2 sum_(j<n) eta_j^(2-beta)
                           <=(1/4) eta_n^(2-beta),
       4 sum_(j>n) eta_j^-beta <=(1/4) eta_n^-beta.       (LSF3.1)

An infinite superlacunary sequence with these conditions exists: the first
condition requires only taking each new eta_n large; a sufficiently large
uniform lower ratio pays the second tail condition. Further enlargements
preserve all previously imposed requirements.

If |cos(eta_n v1)|>=3/4, the nth term therefore determines the sign, with

       |D_(w_n)P_N(v1)| >=(5/2) eta_n^-beta.             (LSF3.2)

Since beta<2, increasing eta_1 further ensures this exceeds twice
`m0(w_n)=pi^2 eta_n^-2` for every n. Therefore, at any time with
eta(t)<=1, the soft selector SATURATES exactly:

       H(D_(w_n)P_N/(eta(t)m0(w_n)))
                              =-sign(cos(eta_n v1)).    (LSF3.3)

The ratio has a strict margin greater than one. Every sampled identity
therefore persists on a nonempty open state/mark neighborhood. This is
not a merely measure-zero mark test.

## LSF4. Realizing all sign patterns

The frequencies can simultaneously be chosen so that every length-N
sign pattern s in {-1,+1}^N occurs at some v_s in [0,1], with

       s_n cos(eta_n v_s)>3/4,       n<=N.               (LSF4.1)

Here is a direct construction. At stage n-1 keep one nondegenerate
closed interval for each previously realized finite pattern, inside the
strict open inequalities at earlier stages. There are finitely many.
Choose eta_n so large that each such interval contains complete periods
of cos(eta_n v). Inside each interval choose two disjoint nondegenerate
closed subintervals where that cosine is respectively greater than 3/4
and less than -3/4. This gives the next family. The same enlargement can
meet the coarser-error requirement (LSF3.1) and any fixed lower ratio.
Continuing constructs the required infinite sequence and all finite
patterns. No probabilistic independence assumption is being used.

For N=2^j take the N patterns given by the rows of a Sylvester Hadamard
matrix H_N, and denote their realizing velocities by v_i e1.

## LSF5. One exact sharp two-anchor field

For 0<alpha<1 define, with p=1+sigma,

       A_alpha(x)=min(|x1|^(alpha/p),1),
       U_alpha,N(x,v)=A_alpha(x)
                         +alpha[P_N(v1)-P_N(0)].        (LSF5.1)

The anchor and range assertions follow immediately: P_N(0) is its global
maximum, so the bracket lies in [-1/2,0]. In particular the range lies
in [-alpha/2,1].

To check the exact global modulus, put
`r=|x-x'|^(1/p)` and `b=|v-v'|`. The spatial term is bounded by
min(r^alpha,1), while (LSF2.1) bounds the velocity term by
(alpha/2)min(b,1). The elementary inequality

       min(r^alpha,1)+(alpha/2)min(b,1)
                                      <=(r+b)^alpha     (LSF5.2)

holds for all r,b>=0. If r<=1 and b<=1, integrate
alpha u^(alpha-1) from r to r+b and use u<=2. If r<=1 and b>=1,
the minimum increment is 2^alpha-1>=alpha log 2>=alpha/2.
If r>=1 reduce to (1+b)^alpha-1 and use the same two cases.
This proves the required modulus without a hidden factor 1+C alpha.

Because A_alpha has no velocity dependence, (LSF2.2) directly yields the
pointwise full U curvature bound at EVERY phase state.

On the x=0 velocity plane all U values lie in [-alpha/2,0]; on x=e1
they lie in [1-alpha/2,1]. For alpha<=1/4 these are strictly inside
the low and high active cap branches, respectively. The SAME holds on
some open spatial neighborhoods, uniformly over every receiving velocity.
The repaired G from NCF is thus respectively U/(1-2alpha) and
1-(1-U)/(1-2alpha) there. Its full curvature is at most twice that of
U, proving item 4 of LSF1. At intermediate spatial states the capped
field can have corner effects; no pointwise full G-curvature claim is
made there.

## LSF6. Exact common-row matrix and its factor lower bound

Use SSN's product row

       q=m-a S_alpha(U)H(D_w U/(alpha eta(t)m0(w))).

On the low plane S_alpha=+1 and on the high plane S_alpha=-1. Since
D_wU=alpha D_wP_N, (LSF3.3)--(LSF4.1) give exactly (LSF1.1) at
states (0,v_i e1), (e1,v_i e1) and marks w_n. This is one deterministic
continuous-in-state coefficient, generated by one U; the two matrices
are not attached as external tag laws.

Suppose q=<b,c> with bounds B0,C0. Let b_i^+,b_i^- be its factors at
the two corresponding spatial states, and set

       d_i=(b_i^+-b_i^-)/2.

Then ||d_i||<=B0 and <d_i,c_n>=a(H_N)_in. Hence

       a N^2=sum_(i,n)(H_N)_in <d_i,c_n>
          <=sqrt(N) (sum_i||d_i||^2)^(1/2)
                         (sum_n||c_n||^2)^(1/2)
          <=N^(3/2) B0 C0.

The first inequality is the Hilbert-valued matrix operator bound
||H_N||_(ell2->ell2)=sqrt(N), which follows from H_N^T H_N=N Id.
Dividing proves B0 C0>=a sqrt(N). For an almost-everywhere factorization
choose good states and marks in the finite open patches where the same
constant sampled matrix identities hold; Fubini permits a simultaneous
finite selection. The same algebra then applies.

## LSF7. Scope and next use

The construction strengthens a generic arbitrary-row complexity test in a
specific way: even the SSN canonical row of a globally sharp field with
pointwise O(alpha) full U curvature can have unbounded raw feature cost.
Its first-order velocity profiles have uniformly bounded C1 norm. The
small-amplitude high-frequency terms create negligible U curvature cost
but a saturated normalized selector because beta<2.

The spatial profile A_alpha is only continuous at some points. More
fundamentally, no original PDE, ancient true-martingale property, NCF
occupation/compensator estimates, or two-tag actual law is supplied.
The local row-feature samples need not be occupied by such a law. The
construction therefore cannot refute the exact target or an estimate
which uses those additional dynamics. It specifically prevents replacing
that missing dynamic input by a uniform raw factorization assertion
based only on sharpness, pointwise velocity curvature, and the selector
formula. SPA's scale-selected action approximation remains a different
and still potentially useful instrument.
