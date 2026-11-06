# Exact synchronous capacities inside whole-remainder signed transport

Date: 2026-10-26. Provenance: `/root` proposed finite common-floor
synchronous edges and their capacity penalty; `/root/assignment_coupling`
reconstructs feasibility, compensation, bounded potentials, and the
binary-free penalty representation.
Status: exact auxiliary strengthening of SWT, no numerical sign claim.

## SCP1. A genuine zero-cost resource

Use the signed physical bins B_alpha of SWT, with original even
remainders k_0,k_1 in [a,A]|w|^(-1-sigma). For the reflected pair
alpha=+i,-i let mu_i be the positive stable bin mass. Choose a capacity

    0<=f_alpha<=a mu_i.

For any 0<=z_alpha<=f_alpha, remove from BOTH actual marginals the
same measure

    S_alpha(dw)=(z_alpha/mu_i)|w|^(-1-sigma)1_Balpha dw.

Couple that measure on the exact diagonal w_0=w_1. Its action is zero.
The remaining conditional bin distributions are the actual residual
densities after this removal, and can be coupled by SWT's product-cell
plans and null marks. Their densities are nonnegative by the capacity
bound. If a residual bin mass is zero, no product edge uses it.

The signed z_alpha need not be reflection paired. The two original
marginals are restored exactly after the diagonal part is added back.
The residual first moments agree because the SAME possibly non-even
measure was removed from both originally even marginals. Thus their
relative coordinate compensation still cancels. No independent symmetry
of each residual is needed.

The product-flow constraints are now

    sum_beta P_(alpha,beta)+P_(alpha,0)+z_alpha=m_alpha,
    sum_alpha P_(alpha,beta)+P_(0,beta)+z_beta=n_beta,
    0<=z_alpha<=f_alpha.                          (SCP1)

The cost is the unchanged product/null upper matrix C, with zero cost
for z. Rectangle-supremum bounds remain valid for the residual shapes.
So do the affine-compensated bounds ACE1, because the residual first
moments agree. Bounds that assumed a positive conditional density floor
must be rechecked after extraction; they are not automatic here.

## SCP2. Exact capacity dual and robust mass objective

Finite LP duality gives, for the actual masses,

    V_cap(m,n)=max_(phi,psi in D)
       sum_alpha m_alpha phi_alpha+sum_beta n_beta psi_beta
            -sum_alpha f_alpha(phi_alpha+psi_alpha)_+,     (SCP2)

where D is the SAME product/null feasible set SWT2.3. The penalty
comes directly from minimizing -z_alpha(phi_alpha+psi_alpha) over
[0,f_alpha]. A finite capacity does not impose the stronger constraint
phi_alpha+psi_alpha<=0.

Taking the worst paired mass box gives

    U_cap=max_D sum_i mu_i[a Phi_i+(A-a)(Phi_i)_+]
                   +sum_i mu_i[a Psi_i+(A-a)(Psi_i)_+]
                   -sum_alpha f_alpha(phi_alpha+psi_alpha)_+. (SCP3)

Here Phi_i and Psi_i remain sums over reflected signs. Only the original
mass support uses those paired sums. The independent signed capacities
use their own individual pair sums phi_alpha+psi_alpha.

The old individual lower and upper potential bounds remain valid.
When one phi_alpha or psi_alpha increases by h>=0, the original
mass-box support increases by at least a mu_i h, whereas its unique
capacity penalty can increase by at most f_alpha h<=a mu_i h.
Thus the total objective is coordinatewise nondecreasing. The same
feasible upward-clipping argument as MBT3/SWT3 therefore preserves or
increases SCP3 and confines the maximum to the previous finite box.

Negative positive-part penalties need NO additional binary variables:
introduce t_alpha>=phi_alpha+psi_alpha and t_alpha>=0, with objective
-f_alpha t_alpha. At a maximum it can be taken equal to the positive
part. Its finite upper bound is max(Uphi_alpha+Upsi_alpha,0). The
positive mass-support parts still use their original grouped binary
linearization. Thus this strengthens the same finite MILP without
increasing the number of binary sign choices.

If reflection-paired extraction is preferred, impose z_(+i)=z_(-i)=z_i
with 0<=z_i<=f_i<=a mu_i. The penalty becomes

    -sum_i f_i(Phi_i+Psi_i)_+.

The same monotonicity, clipping, and continuous epigraph proof applies.
This paired version is a smaller optional control class, not a needed
compensation condition.

## SCP3. Scope, implementation, and comparison

Setting z=0 recovers the old signed product/null control. Therefore
the strengthened robust upper value is no larger than the old one
for the same verified cost matrix. Negative-cost product edges remain
available; extraction is optional and is not forced on every diagonal.

For a fixed microscopic cutoff eta below the physical annulus, all
extractions use exact original finite measures. The synchronous edges
and the remaining product/null edges fit the same sufficiently padded
finite clock as SWT. They preserve both original marginals, with no
extra floor spent elsewhere. The exterior control remains unchanged.

This is a bounded zero-cost capacity, not a claim that arbitrary
unequal bin shapes can be synchronized. It does not by itself establish
a negative annulus cost, a whole-generator sign, or the target theorem.
