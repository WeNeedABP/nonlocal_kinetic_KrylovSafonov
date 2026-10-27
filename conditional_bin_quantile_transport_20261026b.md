# Conditional-quantile refinement of signed physical-bin transport

Date: 2026-10-27. Author/reconstruction: `/root/entropy_flux/tube_adjoint`.
Provenance: `/root/entropy_flux` proposed the fractional conditional-quantile
envelope and its use in the physical-bin minimax; this author independently
derives the sharp envelopes, exact lifts, and finite integration enclosure.
Status: **proved auxiliary refinement, with a separately justified optional
partial fixed-floor extraction in CBQ7**. CBQ1--6 use no capacities.
It supplies an exact all-kernel upper-cost interface, not a negative-generator
certificate or a solution of the unrestricted target.

Inputs read completely: MBT in `whole_remainder_mass_box_transport_20261026b.md`
(`db968bc915b12829420176e9067fa6ebafbdd934`), RPA in
`whole_remainder_rank_permutation_20261026b.md`
(`bbe27bedefc71c904113fb83c2c15141ff24bb2e`), and SWT in
`signed_whole_remainder_transport_20261026b.md`
(`12584edf673a58de7eb23fa09bb71c76ce86c514`).
For CBQ7, SCP was also read completely in
`whole_remainder_synchronous_capacity_20261026b.md`
(`1d6775509029f4db65385ca1f67d17a3c0847e97`).

## CBQ1. Sharp conditional quantiles in reference-mass coordinates

Let `mu>0`, `0<a<=A`, and let a measurable `b:[0,mu]->[a,A]` have
total mass `M=int_0^mu b(t)dt`. Write `F(t)=int_0^t b(v)dv`. Since
`F` is continuous and strictly increasing, its normalized quantile

    T(u)=F^(-1)(u M),        0<=u<=1,

is well defined, with `T(0)=0` and `T(1)=mu`. Both the initial segment
and its complement give the exact elementary bounds

    max{a t, M-A(mu-t)} <= F(t)
                         <= min{A t, M-a(mu-t)}.          (CBQ1.1)

Substituting `F(T(u))=u M` gives the sharper fixed-mass bounds

    max{u M/A, mu-(1-u)M/a} <= T(u)
                         <= min{u M/a, mu-(1-u)M/A}.     (CBQ1.2)

Optimizing these inequalities over `a mu<=M<=A mu` yields

    t_-(u):=mu a u/[a u+A(1-u)]
       <=T(u)<=
    t_+(u):=mu A u/[A u+a(1-u)].                       (CBQ1.3)

For the lower bound, the minimum of the maximum in CBQ1.2 occurs
where its two affine terms agree, at
`M=a A mu/[a u+A(1-u)]`. For the upper bound, the maximum of the
minimum occurs at `M=a A mu/[A u+a(1-u)]`. Both masses belong to the
permitted interval. Equivalently, solve the two-line intersections
directly; the cases `u=0,1` follow by continuity.

The bounds are pointwise sharp. For a fixed `u` in `(0,1)`, take
`b=A` before `t_-(u)` and `b=a` afterwards to attain the lower bound.
Take `b=a` before `t_+(u)` and `b=A` afterwards to attain the upper
bound. These examples may depend on `u`; simultaneous attainment of
an entire endpoint curve by one density is neither needed nor claimed.

Both envelope functions are increasing and continuous. In reference
mass coordinates their gap satisfies the quantitative bound

    0<=t_+(u)-t_-(u)<=mu (A-a)/(A+a),                   (CBQ1.4)

with equality at `u=1/2`. Indeed, with `D=A-a` and `q=u(1-u)`, the gap is
`mu D(A+a)q/[a A+D^2 q]`, an increasing function of `q in[0,1/4]`.
For `a=A` the quantile is exactly `mu u`. No regularity of `b` is used.

## CBQ2. Increasing physical marks on signed stable bins

Let `B_i=[l_i,r_i]` be a compact signed physical bin avoiding zero,
with reference measure `nu(dw)=|w|^(-1-sigma)dw`, `0<sigma<2`, and
mass `mu_i=nu(B_i)`. Define the increasing reference coordinate and inverse

    S_i(w)=int_(l_i)^w nu(dz),       x_i=S_i^(-1).

If an actual kernel restricted to this bin is `k(w)dw=b_i(S_i(w))nu(dw)`
with `a<=b_i<=A`, its normalized conditional mark quantile `Q_i(u)` obeys

    Q_i(u) in I_i(u):=[L_i(u),R_i(u)]
          :=[x_i(t_(i,-)(u)),x_i(t_(i,+)(u))].          (CBQ2.1)

These are increasing-coordinate quantiles on BOTH signs. For a positive
bin `[l,r]`,

    x_i(t)=(l^(-sigma)-sigma t)^(-1/sigma).

For its reflected negative bin `[-r,-l]`,

    x_(-i)(t)=-(r^(-sigma)+sigma t)^(-1/sigma).

In particular reflection of an actual law means
`Q_(-i)(u)=-Q_(+i)(1-u)`, not `-Q_(+i)(u)` in this convention.
For the null label define `Q_0(u)=L_0(u)=R_0(u)=0`.
All intervals depend only on the bin, `a,A,sigma`, and `u`; they do not
depend on its unknown actual mass or density. They remain inside their
whole physical bin and collapse to its endpoints at `u=0,1`.

## CBQ3. Exact conditional lifts of every transport block

Use SWT's signed bins and arbitrary actual even marginal kernels
`k_0,k_1` with the bounds `a nu<=k_i<=A nu` on the finite annulus.
Their signed masses have the original paired form

    m_(+i)=m_(-i)=m_i,   n_(+i)=n_(-i)=n_i,
    a mu_i<=m_i,n_i<=A mu_i.

Let `P` be ANY feasible partial transport matrix with those signed
row/column sums, allowing null entries as in MBT/SWT. For a nonnull
block `(i,j)`, let `Q_i^0,Q_j^1` be the actual normalized conditional
quantiles of its respective marginals. Either of the maps

    u |->(Q_i^0(u),Q_j^1(u)),
    u |->(Q_i^0(u),Q_j^1(1-u)),      0<u<1,           (CBQ3.1)

pushes Lebesgue probability to a coupling of these two actual conditional
laws. Multiply the chosen coupling by `P_ij`. One-null blocks use the
corresponding conditional law and a fixed zero in the other coordinate.
Summing over blocks restores EXACTLY both actual finite signed marginals:
the first marginal in row `i` is its actual conditional law times
`sum_j P_ij=m_i`, and similarly for each column. Couplings may be chosen
independently in different blocks, including different blocks from one row.
No common conditional density or common actual bin mass is assumed.

For a continuous receiving cost, write

    H(d)=g(W+d)-g(W)-ell d,                           (CBQ3.2)

where `ell` is any fixed finite gauge, possibly zero or `g'(W)`.
The gauge integrates to zero because both complete finite annulus
marginals are even and have zero first moment. Thus the sum of this
compensated block cost is the same finite generator action as SWT's raw
cost. It is not necessary to give the JOINT coupling central symmetry.

For each block set

    E^+_ij(u)=sup_(x in I_i(u),y in I_j(u)) H(x-y),
    E^-_ij(u)=sup_(x in I_i(u),y in I_j(1-u)) H(x-y),
    U^+_ij=int_0^1 E^+_ij(u)du,
    U^-_ij=int_0^1 E^-_ij(u)du.                      (CBQ3.3)

The cost of the first actual lift in CBQ3.1 is at most `U^+_ij`, and
that of the second is at most `U^-_ij`. Let `C^rect_ij` be any verified
whole-bin rectangle upper bound on `H(x-y)`, including one-null cells.
A product conditional lift has cost at most that bound. Consequently

    U_ij=min{C^rect_ij,U^+_ij,U^-_ij}                 (CBQ3.4)

is an implementable uniform block upper bound: choose the coupling
associated to a minimizing one of these three deterministic bounds.
This selection need not minimize the unknown actual block cost. Every
selected candidate already preserves its two actual conditional laws.
The bounds retain their signs; no positive part is inserted.
Since `H(0)=0`, take `U_00=C^rect_00=0`.

It follows for every actual kernel pair and every feasible `P` that
there is an exact original-marginal annulus coupling with action at most

    sum_(i,j not both0) P_ij U_ij.                    (CBQ3.5)

All inverse-CDF maps are measurable for Borel state-dependent kernels:
the condition `Q_i(u)<q` can be expressed by the measurable conditional
CDF at `q`. Fixed finite comparisons choose the block mode measurably.
The same finite padded clock and deterministic tie-breaking among LP
vertices used in MBT/SWT therefore implement the construction. A cutoff
below the fixed annulus leaves its actual densities unchanged. No new
infinite-rate process or unproved rough-kernel limit is asserted.

## CBQ4. Same paired-mass minimax, improved matrix

Let `V_U(m,n)` be the partial-transport minimum with matrix `U` and
the actual signed paired masses. By CBQ3,

    I_signed(k_0,k_1)<=V_U(m,n)<=V_Crect(m,n).         (CBQ4.1)

The first inequality is an existence-of-control upper bound and the
second follows entrywise from `U<=C^rect`. The original SWT finite
duality therefore applies to this new matrix without changing its
paired-mass support function:

    max_(paired m,n) V_U(m,n)
      =max_(phi_i+psi_j<=U_ij,
             phi_i<=U_i0, psi_j<=U_0j)
          sum_i mu_i [a Phi_i+(A-a)(Phi_i)_+]
         +sum_i mu_i [a Psi_i+(A-a)(Psi_i)_+],         (CBQ4.2)

where `Phi_i=phi_(+i)+phi_(-i)` and similarly for `Psi_i`. Only the
matrix changes. As in SWT, the maximum of the convex finite transport
value over the box occurs at a mass vertex; its global upper bound
must be certified, not inferred from a maximizing incumbent.

For a fixed annulus, the new uniform bound is no larger than the old
rectangle one. SWT's convergence as the physical-bin mesh tends to
zero is inherited: CBQ4.1 supplies the lower inequality against every
actual optimal action, while `max V_U<=max V_Crect` supplies the same
vanishing rectangle-oscillation error from above. This does not assert
that the new matrix already gives the exact continuum minimax on a
coarse mesh. It deliberately discards coherence between quantile
uncertainties and between matrix entries.

The existing independent exterior channels remain unchanged. Every
finite annulus marginal is spent once. The zero/null padding has no
generator cost. No new tail term, factor two, or marginal drift is hidden.

## CBQ5. Rigorous finite partition of the conditional quantile

Take a partition `0=u_0<...<u_M=1`. Monotonicity implies that over
`u in[s,t]=[u_(r-1),u_r]`, the same-rank difference belongs to

    D^+_ij[s,t]=[L_i(s)-R_j(t), R_i(t)-L_j(s)],

while the reversed-rank difference belongs to

    D^-_ij[s,t]=[L_i(s)-R_j(1-s), R_i(t)-L_j(1-t)].   (CBQ5.1)

Therefore the finite sums

    U^sign_(ij,partition)
       :=sum_r (u_r-u_(r-1)) sup_(d in D^sign_ij) H(d) (CBQ5.2)

are genuine upper bounds for `U^sign_ij`. Their minima with the old
rectangle bound in CBQ3.4 remain implementable upper bounds, by choosing
the corresponding exact conditional lift. The interval maxima must
themselves be enclosed, for example by exact critical-point isolation
or verified derivative/grid bounds. Point-sampled maxima and ordinary
quadrature without errors do not supply CBQ5.2.

There is no omitted integration error: each entire subinterval is
covered by its displayed interval. For continuous `H`, these sums
converge to CBQ3.3 as the partition mesh tends to zero. Quantitatively,
`|t'_+|,|t'_-|<=mu_i A/a` and
`x_i'(t)=|x_i(t)|^(1+sigma)`, so all interval endpoints are Lipschitz
with constant

    D_i=(mu_i A/a) max_(w in B_i)|w|^(1+sigma),   D_0=0.

If `H` is Lipschitz with constant `L_H` on the relevant compact
difference set, the over-enclosure in each sign obeys

    0<=U^sign_(ij,partition)-U^sign_ij
          <=L_H (D_i+D_j) max_r(u_r-u_(r-1)).         (CBQ5.3)

Indeed each endpoint of the union difference interval extends the
pointwise difference interval by at most `(D_i+D_j)(t-s)`; the maximum
of a Lipschitz function changes by no more than that distance times
`L_H`. This also proves convergence without numerical quadrature.

## CBQ6. Synchronization scope and a simple strict refinement

The constants `a,A` in CBQ1--5 apply to the actual densities whose
conditional laws are lifted. They cannot be reused after extracting
an arbitrary same-bin common measure. Such extraction can leave zero
residual density on a subset even if both original densities were
bounded below by `a`. Mass-conditioned common-capacity or maximal-overlap
extractions are therefore NOT included in this theorem or its minimax.
Setting their capacity to zero is the safe direct implementation.

A separately specified subtraction `c nu` with `0<=c<a` is allowed
only by applying the entire theorem to the actual residuals with new
bounds `a-c,A-c`, and spending the subtracted measure separately. More
general depleted laws require their own justified conditional envelopes
and may change the finite optimization. Merely retaining the old mass
box while applying CBQ1.3 to depleted residuals is invalid.

For a simple strict comparison, take `a=A`, the same physical bin in
both coordinates, and `H(d)=d^2`. Their conditional quantiles are then
identical and known: `Q_i(u)=x_i(mu_i u)`. Thus `U^+_ii=0`, whereas the
whole-bin rectangle supremum equals the strictly positive square of the
bin width. At general contrast the envelope remains narrower in
reference mass coordinates by CBQ1.4, although no strict improvement of
every cost or every global worst-kernel value is asserted.

## CBQ7. Safe optional partial synchronization, with a sharp ratio bound

This section is a separate refinement proposed by `/root/entropy_flux`;
the normalized-ratio improvement below was supplied by the present author.
Fix `0<=theta<1`. On signed bin `i` allow a synchronous amount

    0<=z_i<=f_i:=theta a mu_i,

and extract `(z_i/mu_i)nu` from BOTH actual marginal measures. Its
exact diagonal coupling has zero action. Write `c_i=z_i/mu_i`. The
residual density in that bin lies in

    [a-c_i,A-c_i] nu,          0<=c_i<=theta a.       (CBQ7.1)

A simple valid shape envelope uses lower `(1-theta)a` and upper `A`.
There is a sharper one because CBQ1.3 depends only on the upper/lower
ratio. That ratio is nondecreasing in the subtraction:

    (A-c_i)/(a-c_i)
       <=(A-theta a)/[(1-theta)a].                  (CBQ7.2)

Consequently ALL these normalized residual conditional laws satisfy
CBQ2.1 with the fixed SHAPE parameters

    a_shape=(1-theta)a,     A_shape=A-theta a.       (CBQ7.3)

For full precision, these are not asserted to bound the unnormalized
residual intensity for every `c_i`. Multiplying the residual density by
`a_shape/(a-c_i)` leaves its normalized law unchanged and puts its
coefficient between `a_shape` and
`a_shape(A-c_i)/(a-c_i)<=A_shape`. This proves applicability of CBQ1--2.
The ratio bound is sharp within this argument at `c_i=theta a`.

Build a SINGLE upper matrix `U^theta` using CBQ3--5 with these shape
parameters, independent of all actual masses and extraction amounts.
Then choose the fixed-capacity partial-transport optimization

    sum_j P_ij+P_i0+z_i=m_i,
    sum_i P_ij+P_0j+z_j=n_j,
    P>=0, 0<=z_i<=f_i,                              (CBQ7.4)

with objective `sum P_ij U^theta_ij`; `z_i` has zero cost. Every
feasible point lifts exactly by extracting the specified stable
measures and using the ACTUAL residual conditional quantiles.

The original signed masses still have the paired box `[a mu_i,A mu_i]`.
They must NOT be replaced by the shape parameters in this optimization.
The exact robust dual is SCP's original fixed-capacity formula:

    max_D sum_i mu_i[a Phi_i+(A-a)(Phi_i)_+]
         +sum_i mu_i[a Psi_i+(A-a)(Psi_i)_+]
         -sum_(signed i) f_i(phi_i+psi_i)_+,         (CBQ7.5)

where `D` uses `U^theta`. The proof is finite LP duality followed by
the original paired-mass support function, exactly as in SCP2.
The coordinatewise monotonicity needed for the bounded dual and
c-transform tightening persists since `f_i<=a mu_i`. This is NOT
MCC's adaptive-capacity three-choice adversary; that formula does not
apply to the present optional partial stable-floor extraction.

Signed amounts `z_(+i),z_(-i)` may differ. Their residual marginals
then need not be even individually, but the same extracted measure
was removed from both coordinates. Their relative first moments and
coordinate-truncated first moments still cancel. Adding back the
synchronous edges restores both complete original even marginals.
Thus the raw/affine-gauge identity and compensation are preserved.

At `theta=0` this is exactly the no-capacity construction. For positive
`theta`, widening the shape envelope can offset the extra synchronous
resource; no monotone improvement in `theta` is asserted. Taking the
minimum among separately valid tested `theta` choices is again valid.
Forcing a fixed full-band extraction `b nu`, `0<=b<a`, is the distinct
simpler operation already described in CBQ6: then the actual residual
mass box really is `[a-b,A-b]mu`, and its synchronized floor has zero
annulus action.
