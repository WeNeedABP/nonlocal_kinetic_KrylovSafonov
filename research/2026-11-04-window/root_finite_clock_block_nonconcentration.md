# All-dimensional nonconcentration from ordinary finite jump clocks

Date: 2026-11-04. Author: /root. Abbreviation: FBN.
Status: auxiliary theorem candidate; independent audit requested.
This extends the clock mechanism of LCK to every dimension by using
short deterministic time blocks. The conclusion is asymptotic
nonconcentration with an arbitrarily small exceptional mass, not a
uniform density bound for a fixed jump size. No infinite-activity
extension is asserted.

Inherited input: BMK, `../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md`,
Git blob `d9479933fac674a83de5cc395096947959744770`, and its audit
`cfb7f7f2e9a1251c8dfc5b17c09856e1f5ee73b1`. LCK,
`regularization_lattice_clock_spatial_krylov.md`, frozen
`3082050377f656297ae941eaa8c534b2b005c9ab`, suggested the decisive
ordinary-time change of variables. FBN uses a different, capped-block
decomposition; LCK's one-dimensional bound is quantitatively stronger.

## FBN1. Two finite-clock classes

Let 0<epsilon<=1. On [0,1] let V be an existing purely discontinuous
martingale in R^d, with no other velocity drift or noise, and let X'=V.
Assume deterministic initial phase, reduced to (0,0) by a Galilean
translation, and an even predictable jump compensator n_t(dw)dt.
All retained histories, including an initial tag, may affect this row.
Assume

    supp n_t is contained in {|w|<=R epsilon},
    lambda_A I <= (1/2)int ww^T n_t(dw) <= Lambda_A I.
                                                               (FBN1)

The constants R,lambda_A,Lambda_A are fixed. We consider either of the
following more specific finite-activity hypotheses.

**Spatial class.** There is a deterministic finite measure nu_epsilon
on {|w|<=R epsilon}, of mass at most M_0, such that

    n_t(dw)<=epsilon^(-2)nu_epsilon(dw).                         (FBN2)

There are d deterministic disjoint mark sets C_(j,epsilon) for which

    n_t(C_(j,epsilon))>=lambda_0 epsilon^(-2),
    |det(w_1,...,w_d)|>=c_0 epsilon^d
        whenever w_j belongs to C_(j,epsilon).                   (FBN3)

This includes coordinate nearest-neighbor lattice clocks with lower
rates in every coordinate. It also includes stable-annulus densities
after diffusive normalization, by choosing d narrow positive cones.

**Phase class.** Instead of FBN2--3, assume

    n_t(dw)=k_t(w)dw,
    0<=k_t(w)<=M_1 epsilon^(-d-2) 1_(|w|<=R epsilon),
    n_t(R^d)>=lambda_0 epsilon^(-2).                              (FBN4)

We retain FBN1 in this class as well. No lower bound on each individual
mark density is needed for the proof. FBN4 implies an upper total rate
M_0 epsilon^(-2), with M_0=M_1|B_R|. Evenness and the absence of other
noise ensure that the physical velocity is constant between jumps.

## FBN2. Statement and exact quantifiers

Let p>1 be the uniform exponent supplied by BMK for FBN1. In the spatial
class put

    q=[(d+2)p-d]/[2+d(p-1)] >1.                                  (FBN5)

For any fixed L>=1 and integer M>=max(d,2), and every epsilon with
tau=L epsilon^2<1, the spatial occupation has a positive decomposition

    dt Law(X_t)(dx)=r_epsilon(t,x)dt dx+eta_epsilon,
    ||r_epsilon||_Lq<=C_(L,M),
    ||eta_epsilon||<=L epsilon^2
          +d exp(-lambda_0 L)+P_(M_0 L){N>M}.                     (FBN6)

Here P_mu denotes a Poisson distribution with mean mu. Replacing that
tail by its elementary Chernoff bound would give the same theorem.
All constants also depend on the fixed structural parameters.

In the phase class there is instead a full phase decomposition

    dt Law(X_t,V_t)(dx dv)=r_epsilon(t,x,v)dt dx dv+eta_epsilon,
    ||r_epsilon||_Lp<=C_(L,M),
    ||eta_epsilon||<=L epsilon^2
          +2 exp(-lambda_0 L/4)+P_(M_0 L){N>M}.                   (FBN7)

Consequently, if epsilon_j tends to zero and E_j are Borel sets whose
Lebesgue measures tend to zero, then the respective actual occupations
of E_j tend to zero. For a chosen error tolerance, first choose L, then
M, and only then epsilon and the measure of E. Constants C_(L,M) are
not asserted to stay bounded as the tolerance tends to zero. The fixed
epsilon laws can retain a no-jump singular component.

## FBN3. Conditional count bounds and capped Janossy domination

Fix a deterministic source time s and condition on its retained past.
On a block (s,s+tau], the total count N is stochastically dominated by
a Poisson count of mean M_0 tau/epsilon^2. This follows from causal
Poisson completion of a bounded-intensity point process, or from its
exponential counting supermartingale. The completion concerns the count;
it does not declare the actual accepted marks independent.

For a subchannel with intensity at least lambda_0 epsilon^(-2), its
conditional first-event survival is at most
exp(-lambda_0 u/epsilon^2). This remains true while other categories
jump: the stopped compensator equation for the event of no subchannel
jump gives the same differential inequality. A union bound therefore
gives d exp(-lambda_0 L) for missing one of the d spatial mark sets.
In the phase class, the probability of no actual jump in the first
quarter or in the last quarter of the block is at most
2 exp(-lambda_0 L/4). For the last quarter, condition first on its own
left endpoint and then use the tower property.

The law of any specified first n ordered jump times and marks, with no
additional jump before the block endpoint, is dominated by

    epsilon^(-2n) product_(i=1)^n [ds_i nu_epsilon(dw_i)]
          on 0<s_1<...<s_n<tau                            (FBN8)

in the spatial class. Each conditional next-event density is bounded by
its deterministic dominating mark measure; all survival factors are at
most one. Iteration of this statement proves FBN8 without a Markov
assumption. In the phase class replace the product by

    (M_1 epsilon^(-d-2))^n product_i ds_i dw_i,
    |w_i|<=R epsilon.                                     (FBN9)

These upper bounds deliberately omit a favorable survival exponential.
The number n is capped by the fixed M before they are used.

## FBN4. Endpoint position density from d jump times

Conditional on the source phase (x,v), the endpoint after n jumps is

    X_(s+tau)=x+tau v+sum_i (tau-s_i)w_i,
    V_(s+tau)=v+sum_i w_i.                                (FBN10)

On the good spatial event, N<=M and every C_(j,epsilon) has been hit.
Choose one index in each set by a deterministic rule on the mark
sequence. For fixed marks and all other jump times, the map from these
d selected times to the endpoint position has determinant at least
c_0 epsilon^d. Its domain is a subset of the ordered simplex; enlarging
the other time integrals to (0,tau)^(n-d) gives the density bound

    C epsilon^(-2n-d) tau^(n-d) M_0^n
       =C epsilon^(-3d) L^(n-d) M_0^n.                    (FBN11)

One may partition over all choices of selected indices; their number is
bounded in terms of d,M. Integrating the fixed mark measures and summing
d<=n<=M yields a conditional spatial endpoint subdensity bounded by

    C_(L,M) epsilon^(-3d)
          1_(|y-x-tau v|<=MR epsilon tau).                (FBN12)

This step would not be valid with a freely moving atomic mark law
without FBN2: the fixed-mark time Jacobian must be integrated against
one deterministic dominating mark measure.

## FBN5. Endpoint phase density from two separated marks

In the phase class, the good event has N<=M and at least one jump in
each of the first and last quarters. Choose two such indices. Their
times differ by at least tau/2. For fixed times and all other marks,
the map from the two selected marks to (X_(s+tau),V_(s+tau)) has
absolute determinant

    |s_j-s_i|^d >=(tau/2)^d.                              (FBN13)

This is the determinant of the two-by-two block matrix with columns
((tau-s_i)I,I) and ((tau-s_j)I,I). Integrate the other n-2 marks over
their radius R epsilon balls, use FBN9, and integrate the ordered times
over a subset of (0,tau)^n. For each n the density is bounded by

    C^n epsilon^(-2n-2d) tau^(n-d)
       =C^n L^(n-d) epsilon^(-4d).                        (FBN14)

Partitioning over the two chosen indices and summing 2<=n<=M changes
only C_(L,M). The resulting conditional phase endpoint subdensity is at
most C_(L,M)epsilon^(-4d), supported in

    |y-x-tau v|<=MR epsilon tau,     |u-v|<=MR epsilon.     (FBN15)

There is no claim of a density after just one jump in higher dimension.
The separated two-mark determinant is the reason the phase proof works.

## FBN6. Comparison with one actual BMK observation

Take h_0=C_0 epsilon^2 with a structural C_0 large enough for BMK.
The fourth moment is at most R^2 epsilon^2 times the second moment,
so BMK's jump-size requirement is satisfied. Extend the process after
one with an admissible constant row if required by its time rectangle.
Observe the deterministic source law in characteristic coordinates
(X_s-sV_s,V_s) using covariance 2a_*Sigma_(s,s+h_0), and return it to
PHYSICAL phase at the SAME time s. Thus f_s is the density of
(X_s,V_s)+G, where G is independent and has covariance

    2a_*int_0^(h_0) ((-r)I,I) ((-r)I,I)^T dr.

Its center is (X_s,V_s), not (X_s+h_0 V_s,V_s). BMK's alternative
outgoing-position convention is related by a determinant-one shear;
its Lp estimate therefore gives this same-time version as well.
BMK and the martingale second moment give

    int_0^1 int f_s^p <=C,
    int_0^1 int (1+|v|^2)f_s <=C.                          (FBN16)

Transport this SAME observed phase by tau: (x,v)->(x+tau v,v).
Its centered added Gaussian has covariance

    Q_tau=2a_*int_0^(h_0)
               ((tau-r)I,I) ((tau-r)I,I)^T dr.             (FBN17)

After scaling position by epsilon^3 and velocity by epsilon, this is
a fixed positive definite matrix depending only on L,C_0,a_*.
Its density is therefore at least c_(L,M)epsilon^(-4d) throughout
the rectangle FBN15. Its position projection has covariance

    2a_*h_0[(tau-h_0/2)^2+h_0^2/12] I,

and density at least c_(L,M)epsilon^(-3d) on FBN12's ball.
Thus the good conditional kernels in FBN12 and FBN15 are dominated
by structural multiples of these exact Gaussian observation kernels.

For the spatial projection g_s^tau(y)=int f_s(y-tau v,v)dv, split the
velocity integral at radius R' and optimize to obtain

    g_s^tau(y)<=C A^(2/((d+2)p-d))
                        B^(d(p-1)/((d+2)p-d)),
    A=int f_s(y-tau v,v)^p dv,
    B=int(1+|v|^2)f_s(y-tau v,v)dv.                        (FBN18)

Raising to q in FBN5 and applying Holder over (s,y) proves a uniform
Lq bound for g_s^tau. The phase shear itself has determinant one and
preserves the Lp norm. No spatial moment or density of the unobserved
source law has been assumed.

## FBN7. Actual occupation decomposition and passage to small sets

For each target t>=tau, use the good event in its own deterministic
block (t-tau,t]. Restrict the actual endpoint measure to that event.
Conditional kernel domination and FBN16--18 show that this good
occupation has a density bounded by C_(L,M) times the observed source
density at s=t-tau (with the indicated phase shear or projection).
Translation of physical time preserves its integrated Lp or Lq norm.

The bad occupation consists of t<tau and the complement of those good
events. Its mass is at most tau plus the conditional bad-event bounds
in FBN3, integrated over t. This proves FBN6--7. The good events may
overlap as subsets of path space, but each target time is used exactly
once; no sum of overlapping source cohorts is present.

For Borel E, Holder bounds the good mass by C_(L,M)|E|^(1-1/q), or
C_(L,M)|E|^(1-1/p) in phase. Given any tolerance, choose L so the missing
event term is small, M so the Poisson tail is small, and finally take
epsilon and |E| small. This proves the sequential nonconcentration
claim without assuming that any singular remainder has a density.

## FBN8. What still prevents application to the exact target

FBN1's covariance and maximum-jump bounds alone are insufficient for the
proof. FBN2--4 supply a finite rate of order epsilon^(-2), and the literal
affine flights give FBN10. The full stable-comparable target has infinitely
many smaller jumps between any two selected coarse events. Conditioning
on only the coarse clock does not restore FBN10, and an approximate path
identity does not imply domination on arbitrary Borel sets.

The deterministic-grid HQC coding example fails the ordinary-time
conditional event bounds. FBN proves a real distinction between that
example and these finite-clock models, while leaving the original
small-mark component as an explicit further mathematical obligation.
