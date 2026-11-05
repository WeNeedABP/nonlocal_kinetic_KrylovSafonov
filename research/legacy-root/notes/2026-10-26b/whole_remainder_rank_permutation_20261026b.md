# Finite rank permutations of the entire unequal even remainder

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: exact auxiliary coupling and worst-kernel upper bound. No global
contracting profile or numerical sign certificate is claimed.
Computational coordination: `/root/entropy_flux` tests this new resource
allocation using actual nonconvex spline costs; the present note supplies
the exact marginal and upper-bound interface.

## RPA0. Relation to earlier controls

CTM3 in `coupling_transport.md` proves monotone transport optimal for a
specified class of CONVEX difference costs on the asymmetric residuals
left after extracting a full coalescing reset. That proof does not apply
to the nonconvex centered kinetic costs below. Its finite-variation
compensation identity also concerns different residual marginals.

QSR uses the whole two unequal EVEN remainder marginals and, at each
common quantile rank, chooses synchronous or opposite signs. UBA/FAC
allows finite assignments on separately reserved common-floor marginals.
The present change is to permute the ranks of the ENTIRE unequal even
remainder. It spends no additional floor or intensity budget. The finite
transport-polytope algebra is shared with UBA; the new admissible resource
and cost are actual remainder quantiles, with QSR retained outside the
chosen band and on its diagonal blocks.

## RPA1. Exact finite-band coupling

Fix two even densities

    k_i(w)=kappa_i(w)|w|^(-1-sigma),
    a<=kappa_i<=A,  0<a<=A,  0<sigma<2.

Write x_i(q) for the positive tail inverse. Then the pushforward of dq
by x_i is exactly k_i(w)1_(w>0)dw. Fix a finite common rank band
B=[q_-,q_+] with 0<q_-<q_+<infinity. Let Pi be ANY finite measure on
B x B with both marginals equal to Lebesgue measure restricted to B.
Outside B retain the same-rank QSR construction.

For each (q,q') in B x B choose e(q,q') in {-1,+1} and put one copy
of dPi on each of the two centrally opposite paired marks

    (x_0(q), e(q,q')x_1(q')),
    (-x_0(q), -e(q,q')x_1(q')).                     (RPA1.1)

Each coordinate therefore has exactly its positive and negative tail
measure on the band, irrespective of e. Adding the unchanged outside
band coupling restores exactly k_0 and k_1. The joint measure is
centrally symmetric. Its band mass is 2(q_+-q_-), exactly the mass
already used by the original same-rank control. No diagonal or reflected
copy is added on top of the same marginal budget.

Let Delta_z g(W)=g(W+z)+g(W-z)-2g(W). Choosing e=+1 or -1 according
to the smaller of the two centered costs gives the band generator

    integral_(B x B) c_W(q,q') dPi,
    c_W(q,q')=min{Delta_(x_0(q)-x_1(q')) g(W),
                  Delta_(x_0(q)+x_1(q')) g(W)}.     (RPA1.2)

The central pair cancels its compensation term exactly. Both marginals
are even, so this construction produces no additional drift under the
usual symmetric/PV convention. The finite band is bounded away from
zero and infinity in physical mark size, uniformly using a,A and q_±.
It therefore introduces no new Levy-integrability or tail issue. The
outside QSR part is integrable for g C2 near W and growth beta<sigma.

In particular a Lebesgue-measure-preserving bijection pi:B->B gives
Pi(dq,dq')=dq delta_(pi(q))(dq'). Equal-length cell permutations with
translation inside each cell are elementary examples. The diagonal
pi(q)=q is a competitor, so optimizing this enlarged class can never
raise the actual minimal generator cost.

## RPA2. Unequal rank bins and a finite transport matrix

Partition B into intervals I_i of lengths m_i>0. Choose P_ij>=0 with

    sum_j P_ij=m_i,   sum_i P_ij=m_j.                (RPA2.1)

For i!=j, put on I_i x I_j the product measure
P_ij(dq/m_i)(dq'/m_j). On diagonal block i put
(P_ii/m_i)dq delta_q(dq'). Both rank marginals are exactly dq. The
diagonal uses QSR's rank identity, not an independent product sample.

Define the actual costs

    C_ij=(m_i m_j)^(-1) integral_(I_i x I_j)c_W dq dq', i!=j,
    C_ii=m_i^(-1) integral_(I_i)c_W(q,q)dq.          (RPA2.2)

The band action is exactly sum_ij P_ij C_ij. Its finite LP minimum
is an admissible upper bound for the infimum over ALL rank plans.
This direction matters: an LP dual lower bound for this minimization
does not furnish an upper bound on the controlled generator.

A feasible primal matrix alone is enough for an upper bound. If exact
row/column bookkeeping is needed, start from P=diag(m_i) and transfer
mass around directed cycles: subtract delta from each affected diagonal
and add delta along the cycle, with delta no larger than every available
diagonal mass. These updates preserve the marginals exactly. More
generally every feasible P has its off-diagonal circulation decomposable
into finitely many directed cycles; their total use at node i is
m_i-P_ii. This gives an exact finite representation without interpreting
a slightly infeasible floating LP output as a coupling.

## RPA3. A robust upper bound for arbitrary measurable kernels

Set l=a^(1/sigma), h=A^(1/sigma), r(q)=(sigma q)^(-1/sigma). Then

    x_i(q) in [l r(q),h r(q)].                     (RPA3.1)

Define the rectangular envelope

    E_W(q,q')=sup_(x in [l r(q),h r(q)],
                   y in [l r(q'),h r(q')])
                      min{Delta_(x-y)g(W),Delta_(x+y)g(W)}.

For off-diagonal bins take U_ij to be the product-bin average of E_W.
For diagonal bins take U_ii to be the average same-rank QSR triangle
envelope. Then C_ij<=U_ij for every actual pair of measurable kernels,
and

    inf_(P feasible) sum P_ij C_ij
                  <= min_(P feasible) sum P_ij U_ij.        (RPA3.2)

The right side is therefore a UNIFORM upper bound for an admissible
whole-remainder control at every contrast, including A/a=2. Together
with the unchanged QSR upper bound outside B it bounds the full
remainder generator. It is no worse than the same diagonal envelopes,
because P=diag(m_i) remains feasible. It need not be the exact minimax
value: the entrywise supremum discards coherence both within each
quantile and between the matrix entries.

Even more simply, replace each off-diagonal averaged envelope by the
supremum on the endpoint rectangle

    x in [l r(sup I_i),h r(inf I_i)],
    y in [l r(sup I_j),h r(inf I_j)].               (RPA3.3)

This is coarser but remains a rigorous upper matrix. Costs may be
negative; all inequalities hold with their signs, without taking a
positive part. No interchange of sup over kernels and inf over plans
is asserted. For any chosen feasible P, the pointwise inequality gives
the bound directly.

### Scalar reduction and a finite enclosure

For a general positive rectangle x in [u_0,v_0], y in [u_1,v_1],
put s=x+y, d=x-y. For fixed s in [u_0+u_1,v_0+v_1], the admissible
d interval is

    D_s=[max(2u_0-s,s-2v_1), min(2v_0-s,s-2u_1)].

The exact rectangle supremum is

    max_s min{Delta_s g(W), max_(d in D_s)Delta_d g(W)}.     (RPA3.4)

This follows because the sum alternative is constant at fixed s and
max_d min(f(d),a)=min(max_d f(d),a) on a compact interval. It extends
the equal-rank triangular scalar reduction without imposing a false
same-radius condition on off-diagonal entries.

Alternatively, a Cartesian grid including the rectangle boundaries
with maximal spacings h_x,h_y gives a certified upper bound from its
largest sampled cost plus

    (h_x+h_y)/2 * min{2||g'||_infinity,
                     2||g''||_infinity(v_0+v_1)}.          (RPA3.5)

Indeed the two centered differences and their minimum are Lipschitz
in l1 mark distance with the displayed derivative bound. Profile
evaluations and all arithmetic still require enclosures. Refining
q-bin subrectangles can reduce the integration enclosure without
requiring the transport matrix to change on every subrectangle.

## RPA4. Finite-proposal SCI implementation

Keep the same common additive floor and microscopic cutoff eta used
by QSR. The actual remainders above eta have finite positive tail mass
F_i(eta), and their truncated quantile maps equal x_i(q) whenever
q<F_i(eta); otherwise use null coordinate marks. Choose eta so that

    q_+ < (a/sigma) eta^(-sigma).                  (RPA4.1)

Then F_i(eta)>=q_+ for both coordinates, so the entire rank band uses
the EXACT original remainder quantiles. No altered small-jump tail
enters its permutation or product-block coupling.

Take the deterministic dominating rank cutoff
M=(A/sigma)eta^(-sigma). The band can be generated by a finite proposal
clock of rate 2(q_+-q_-): sample (i,j) with probability P_ij/(q_+-q_-),
then sample the stated product ranks or diagonal common rank, choose
the minimizing relative sign, and choose the common central sign
uniformly. A permutation graph can instead be sampled by uniform q
and q'=pi(q). The outside-band QSR clock has rate 2(M-(q_+-q_-)),
with null coordinates when required. These rates sum to the original
finite QSR proposal rate 2M.

The unchanged shared additive floor reconstructs the desired SCI
marginals below eta. Central pairing cancels compensation on each
finite channel. Thus the modification is implemented by the same
finite interlacing construction, not by a new singular infinite-rate
process. Its action on the fixed band is exact, and the old QSR
O(eta^(2-sigma)) small-mark generator approximation remains unchanged.

At state-dependent base points, tail inverses and finite cost entries
are measurable. A deterministic tie-breaking choice among finite LP
vertices gives a measurable optimal matrix for fixed cells. For a
literal globally dominated finite-proposal construction keep the band
inside [0,M]; if an intrinsically scaled band is used, localize or cap
it accordingly. These instantaneous facts do not construct a coupled
limit process or prove a global Lyapunov inequality.

## RPA5. A strict nonconvex gain already inside contrast two

Here is an exact example showing that the new class is strictly larger
in useful cost terms than same-rank sign selection. Take sigma=1,
k_0=k_1=|w|^(-2), allowed by a=1,A=2. Then x_i(q)=1/q. Use
B=[1,3], I_1=[1,2], I_2=[2,3], and swap cells by q'=q+1 on I_1
and q'=q-1 on I_2.

Choose an even smooth bounded g with g(0)=0, g=-1 on
1/6<=|z|<=1/2, and g=0 for |z|<=1/7 or |z|>=3/5. Such a smooth
plateau function exists. At W=0 the same-rank difference mark is zero
and its sum mark is 2/q>=2/3. Thus QSR has band action exactly zero.
For a swapped pair, writing q in [1,2],

    |1/q-1/(q+1)|=1/[q(q+1)] in [1/6,1/2],
    1/q+1/(q+1)>=5/6.

Its chosen centered cost is therefore -2 at every rank. Integrating
over the band gives action -4. The unchanged outside-band action is
identical, so the full instantaneous generator is strictly improved.

This can be embedded in an admissible positive homogeneous kinetic
cost. For any 0<beta<1, choose a positive smooth even profile phi with
phi=2+g on |z|<=5/2 and phi=|z|^beta for |z|>=4, interpolating
positively between. Set G(Y,V)=|Y|^(beta/2)phi(V/|Y|^(1/2)) for
Y!=0, with G(0,V)=|V|^beta. It is smooth away from the joint origin
and has the kinetic homogeneity for sigma=1. At (Y,V)=(1,0) every
mark tested above stays in the region phi=2+g, so the exact -4 gain
is unchanged. No global contraction property is asserted for G.

The example proves an actual nonconvex improvement for a pair within
the contrast-two class. It does not prove a strict improvement of the
worst-kernel value, nor a negative global margin for any saved profile.
Those are separate computational and analytic obligations.
