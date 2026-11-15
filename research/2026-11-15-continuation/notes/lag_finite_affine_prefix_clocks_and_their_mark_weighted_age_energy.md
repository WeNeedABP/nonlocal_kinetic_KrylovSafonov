# Finite affine prefix clocks and their mark-weighted age energy

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **FAE**, version 1.
Status: exact auxiliary bounds for the next KSU prefix step.
No common-output word summation is asserted.

The finite-horizon refinement below was suggested by /root and checked
here. The age-operator bound was derived here. /root/independent_route
and this author concurrently identified the mark-partition issue in
using an unweighted branch norm for the final output; it is made
explicit in Section 4.

## 1. Keep the finite remaining clock

Use KSU v1, blob `195cf3402445997e8c26f92b6d8e652b7490c0a1`, including
its definitions of A_B and beta_B. For c>0, y,H in R^d and h>=0 put

    R=|y|+|H|^(1/(1+sigma)).

The sharpened affine transition estimate is

    int_0^h A_B(y+bH)
       exp[-c int_0^b |y+uH|^sigma du]db
          <=C min(1,hR^sigma) beta_B(R).           (FAE1)

If R=0 both sides vanish. Otherwise the KSU3 substitution s=bR^sigma
bounds the integrand, including db, by

    C beta_B(R)(1+s)^2
                     exp[-c' min(s,s^(1+sigma))]ds.

The integral up to hR^sigma is at most C min(1,hR^sigma). Thus the
finite clock suppresses very small incoming effective frequencies;
the infinite-clock envelope deliberately loses this factor.

The same proof gives the pointwise waiting-density envelope

    A_B(y+bH) exp[-c int_0^b |y+uH|^sigma du]
       <= C R^sigma beta_B(R) psi_c(bR^sigma),     (FAE2)

where psi_c(s)=(1+s)^2 exp[-c' min(s,s^(1+sigma))]. Its scale is
R^(-sigma). Here R is the ACTUAL incoming effective frequency. At
the next prefix it depends on the preceding age and observation time;
it is not a constant that may be pulled through their integration.

In particular, localizing R to one dyadic shell also localizes
|a(n+S)+Z-tS|, up to the floor |n+S|^(1/(1+sigma)). The associated
affine slab in (a,t) must remain attached to FAE2 in an iteration.

## 2. A uniform age operator with constants approaching the mass bound

Fix one prefix, hence one affine function eta(b)=y+bH on [0,T], and
write lambda(b)=|eta(b)|^sigma. Define the positive operator

    (K_c f)(b)=lambda(b) int_0^b
          exp[-c int_a^b lambda(u)du] f(a)da.

The affine endpoint inequality WFC7 gives the explicit constant
c_e=2^(-sigma-2) in

    int_a^b lambda(u)du>=c_e(b-a)lambda(b).

Consequently the kernel has column and row bounds

    sup_a int_a^T lambda(b)exp[-c int_a^b lambda]db<=1/c,
    sup_b int_0^b lambda(b)exp[-c int_a^b lambda]da<=1/(c c_e). (FAE3)

The first is the exact derivative of the survival exponential. The
second follows by integrating exp[-c c_e(b-a)lambda(b)]; if lambda(b)=0
the row is zero. For every 1<=p<infinity, weighted Holder in each row
and then the column bound prove

    ||K_c f||_(L^p(0,T))^p
          <=c^(-p)c_e^(-(p-1)) ||f||_(L^p(0,T))^p. (FAE4)

No derivative of a coefficient or relation between a phase and a mark
scale appears. The excess over the exact mass factor tends to one
as p decreases to one.

## 3. Literal disjoint-mark routing

For the same prefix set, when lambda(b)>0,

    pi_(j,e)(b)=A_(B_j)(eta(b))/(2lambda(b)), e=+1,-1,
    sum_(j,e) pi_(j,e)(b)<=1,
    g_(j,e)(b)=pi_(j,e)(b)(K_c f)(b).

At lambda=0 define every pi and g to be zero. Then

    sum_(j,e) ||g_(j,e)||_p^p <= ||K_c f||_p^p.    (FAE5)

A mark-weighted form, with zero terms interpreted as zero, is exactly

    sum_(j,e) pi_(j,e)^(1-p)|g_(j,e)|^p
                    =|K_c f|^p sum_(j,e)pi_(j,e)
                    <=|K_c f|^p.                 (FAE6)

FAE6 is unchanged when one identical-phase physical band is subdivided:
the probabilities, rather than a count of labels, are retained.

For clarity, FAE5 also gives a valid but weaker-labelled all-order
statement. Let f_W(a;n,t) be the nonnegative density of arriving at
backward age a after the exact DWG word W, with damping c=a_0 and no
final free interval yet included. Appending (j,e) has exactly the
operator in Section 3, because the current prefix affine frequency
eta_W(b) is independent of the preceding arrival age a.

For n!=0, L_n=|n|^(-sigma/(1+sigma)), the first generation satisfies

    sum_(|W|=1) int_0^t f_W(a)^p da
                     <=C_(sigma,p,a_0)L_n^(1-p).

Indeed the sum of pth powers is bounded by
[|n|^sigma a^sigma exp(-a_0|n|^sigma a^(1+sigma)/(1+sigma))]^p;
the substitution a=L_n u gives the displayed bound. Iterating FAE4--5,

    sum_(|W|=K) ||f_W||_p^p
      <=C L_n^(1-p)[a_0^(-p)c_e^(-(p-1))]^(K-1). (FAE7)

If rho=|epsilon|/a_0<1, choose p>1 sufficiently close to one that

    rho^p c_e^(-(p-1))<1.

Then sum_(K>=1)|epsilon|^(pK) sum_(|W|=K)||f_W||_p^p is finite with
a structural bound times L_n^(1-p), uniformly in all mark complexity.
For n=0 every first transition vanishes. This statement is at a fixed
observed n,t and keeps all words as distinct labels.

## 4. Why FAE7 alone is not the required common-output estimate

The unweighted word norm in FAE7 is representation dependent. For an
exact example, take ONE finite even mark set B and partition it into
J even subsets of equal nu mass. Give every subset the same zero phase
(n_j,zeta_j)=(0,0). Then q_epsilon=a_0+epsilon 1_B is literally the
same physical row for every J. Start at the phase origin and choose
B so that A_B(a n) is not identically zero for one n!=0. Its nonzero
first spatial coefficient is unchanged by the partition.

However A_(B_j)(eta)<=2nu(B)/J uniformly in eta. The first arrival
densities therefore have maximum O(1/J), while their summed mass is
bounded independently of J. Their summed pth-power integrals tend to
zero like J^(1-p). Thus no uniform inequality can recover the summed
physical coefficient from this unweighted branch norm alone.

FAE6 removes this particular dilution at a single split. An all-order
use must also preserve the cumulative mark probabilities and the
affine slabs from FAE2 when different prefixes meet the same final
lattice/time location. Summing or conditioning away those weights
would recreate the original DWG gap. Neither FAE6 nor FAE7 presently
proves the needed merged, translated output estimate.

The next executable step is a joint age/time envelope or Carleson
estimate that is invariant under identical-phase mark subdivision,
retains the finite factor in FAE1, and is stable under the literal
next-prefix operator. KSU already establishes that interface for
exactly two interactions, with the necessary logarithmic loss.
