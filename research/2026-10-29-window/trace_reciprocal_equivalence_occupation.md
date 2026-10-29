# Exact reciprocal equivalence confines the focal trace pathology to exceptional levels

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new complete bridge; author checked, independent audit requested.
This pays a positive-measure-level scope question for the ASH construction.
It does not prove the unrestricted classical Holder target.

Exact sources:

* ASH, `trace_all_orders_singular_line_hitting.md`,
  `4c695d135f9940f65d825d140fac0874a66daa90`, with independent audit
  `coupling_audit_all_orders_singular_line_hitting.md`,
  `b73ca06882edd2d8d7b2f0d39db9636fb2599394`.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`.
* BCS, `trace_bounded_copy_spectrum_uniform_occupation.md`,
  `9787c61555d466c8384379df896b0bb8ee569412`, with audit
  `root_bounded_copy_spectrum_audit.md`,
  `ccc89d14cc8716f0b19aa7a1868821e4ca79b5ec`.
* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`.

## REO1. Exact transformed row at every order

Keep ASH's original linearized-principal row on its live positive cone,

    k(t,x,v,w)=r^(-1-2sigma) a(x,t,r,-r^2w),     r=1/v,

where `0<sigma<2` and

    a(s,y,r,z)=a0+epsilon sum_j theta_j(s,y,r)rho(M_j z),
    theta_j=cos(n_j y+m_j(s)r),       |theta_j|<=1.

The smooth even profile and geometric scales are exactly those of ASH.
Let the pre-exit reciprocal state range in a fixed compact positive
interval `K=[r_-,r_+]`. RCG's EXACT change of variables gives the true
reciprocal row

    q(s,y,r,z)=j_r(z) a(s,y,r,psi_r(z)),
    j_r(z)=|1+z/r|^(sigma-1),
    psi_r(z)=r z/(r+z).                                (REO1.1)

The isolated pole `z=-r` can be assigned any positive value without
changing a Levy measure. The principal-value drift is retained.
This formula is not merely the lower-order generator comparison.

For sufficiently small fixed `delta0>0`, uniformly on the live cone,

    |q-a|<=C|z|,       |z|<=delta0,                    (REO1.2)
    c<=a,q<=C         on those marks.

Indeed `psi_r(z)-z=O(z^2)` and `j_r(z)-1=O(z)`. If either
`rho(M_j psi_r(z))` or `rho(M_j z)` is nonzero, then
`M_j` is comparable to `1/|z|`. The mean-value bound is

    |rho(M_j psi_r(z))-rho(M_j z)|<=C M_j |z|^2<=C|z|.

Only a uniformly bounded number of geometric shells can occur at
one such mark. The phase factor is evaluated at the SAME state and
does not change during this mark comparison. No derivative of its
possibly huge phase frequency occurs. This proves REO1.2, including
the scalar Jacobian contribution.

Consequently

    int_(|z|<=delta0) |q-a|^2 nu(dz)<infinity,
    int_(|z|<=delta0) |z||q-a| nu(dz)<infinity,
    nu(dz)=|z|^(-1-sigma)dz,                            (REO1.3)

uniformly in all states. Both radial integrals are bounded by a
constant times `int_0^(delta0) u^(1-sigma)du`, finite precisely in
the present range `sigma<2`.

## REO2. Large marks have finite rates and two uniform entropy costs

Outside the small interval, `a` is bounded above and below. The
factor `j_r` is comparable near `z=-r` to `|z+r|^(sigma-1)`, and
at infinity to `|z|^(sigma-1)`, uniformly for `r in K`.
Since `sigma>0`, the pole is integrable. The true reciprocal Levy
tail is Cauchy:

    q(z)nu(dz) is bounded by C |z|^(-2)dz for large |z|.

Thus both rows have uniformly finite total intensity on
`|z|>delta0`. Their log ratios satisfy

    |log(q/a)|<=C+C|log|1+z/r||.

The following two relative-entropy rates are uniformly finite:

    int [q log(q/a)-q+a]nu <=C,
    int [a log(a/q)-a+q]nu <=C.                         (REO2.1)

On small marks use REO1.2 and the quadratic Taylor bound for relative
entropy. Near the reciprocal pole the potentially largest integral
is `int_0^c u^(sigma-1)|log u|du`, finite for every `sigma>0`.
The reverse logarithmic term needs only `int_0^c |log u|du`.
At infinity the two relevant integrals are bounded by

    int_1^infinity u^(-2)log u du,
    int_1^infinity u^(-1-sigma)log u du.

All remaining compact regions are harmless. The first-moment
difference on `|z|<=1` is also absolutely integrable, by REO1.3
and the finite off-zero rates. These conclusions are uniform in
the state, initial law and clock history.

In general a global quadratic likelihood cost is NOT finite at the
pole for every order. For example a square of the forward reciprocal
density can fail to be integrable when `sigma<=1/2`. The proof below
uses entropy on large marks, not that false L2 assertion.

## REO3. A true strictly positive likelihood by entropy truncation

Let `Q` be ASH4's already constructed pasted reciprocal law: before
the original cone exit it has row `q` and the exact reciprocal PV
drift; after exit it has the target row `a` and zero symmetric drift.
Fix a finite clock horizon `[s0,S]`. Put the desired rate ratio

    gamma_s(z)=a/q before exit,       gamma_s(z)=1 after exit,

including the exit jump in the first regime. On sufficiently small
marks `|gamma-1|<=C|z|` and `gamma` is in `[1/2,2]`. All remaining
marks have uniformly finite old and desired intensities. Ratios are
finite and strictly positive away from Levy-null exceptional marks.

The stochastic exponential for changing old row `q` to `a` is well
defined: use the square-integrable compensated integral on small
marks and the ordinary finite product on large marks. To prove it
is a TRUE martingale, clamp the ratio toward one,

    gamma_N=max(1/N,min(N,gamma)),       N>=2,

and let `Z^N` be the corresponding likelihood. Its squared-intensity
rate is bounded by a deterministic constant depending on `N`:
small marks have the uniform `O(z^2)` bound and large marks have
finite old rate and bounded ratio. The usual localized `Z^2`/Gronwall
argument therefore gives a true L2 martingale `Z^N`.

Let `h(u)=u log u-u+1`. Clamping toward one decreases this convex
nonnegative function. Ito's formula for `Z^N log Z^N` gives

    E_Q[Z^N_S log Z^N_S]
       =E_Q int_(s0)^S Z^N_(s-) int h(gamma_N)q nu ds
       <= C(S-s0),                                    (REO3.1)

using the second uniform entropy rate of REO2.1 and `E_Q Z^N_s=1`.
This proves uniform integrability, uniformly also after any initial
past conditioning.

The clamped ratios equal the true ratio on all sufficiently small
marks. There are almost surely only finitely many remaining actual
jumps, and their positive ratio products converge. The corresponding
compensator integrals converge by domination by the sum of the old
and desired finite rates. Hence `Z^N_t` converges almost surely to
the true stochastic exponential `Z_t` at every fixed horizon.
Uniform integrability gives `E_Q Z_t=1` and the martingale property.

This limit is strictly positive. On small marks,

    log Z = int log(gamma)[N-q nu ds]
                    +int [log(gamma)-(gamma-1)]q nu ds

has a finite L2 martingale term and absolutely integrable drift,
because `log(gamma)=O(z)` and its correction is `O(z^2)`.
Large marks contribute only finitely many finite log ratios and
finite compensator terms. Thus the total log is finite almost surely.

Define `P` by `dP=Z_S dQ`. Then `P` and `Q` are genuinely equivalent
on the finite-horizon path space. The same argument conditionally
on the initial past gives `E_Q[Z_S|F_initial]=1`, retaining its law.

## REO4. Exact compensator and drift under the target law

The product rule with the likelihood, first on finite-intensity
mark sets and then by the stated integrability, changes the
compensator to `a nu ds` before exit and leaves it there afterward.
The original reciprocal symmetric-truncation drift is

    b_q=PV int_(|z|<=1) z q nu
       =int_(|z|<=1) z(q-a)nu.

The second equality uses the even target row and the absolutely
convergent first-moment difference already proved. The likelihood
changes this drift by `int z(a-q)nu`, cancelling it exactly.
There is no added continuous martingale, and `Y'=R` is unchanged.

Consequently `P` is the actual full target kinetic law with row `a`.
Its well-posedness follows from CFU/BCS, including any fixed initial
phase probability and physical clock shift. The argument can be
performed after every original stopping-time birth by conditioning
on its past; uniqueness of the original inverse state law is not
required.

For completeness both path entropies are bounded. REO3 bounds
`H(P|Q)`. Under `Q`, expectation of the log likelihood gives

    H(Q|P)=-E_Q log Z_S
          =E_Q int_(s0)^S int [q log(q/a)-q+a]nu ds
          <=C(S-s0),                                  (REO4.1)

with the exit indicator understood. The small logarithmic martingale
is L2; absolute large-log integrability is exactly REO2. Thus this
identity does not assume a nonexistent global second moment.

## REO5. The sparse target has L2 occupation, and equivalence transfers AC

Choose the fixed odd `B` in ASH large enough for BOTH its Floquet
comparison and BCS1/6 with digit cost `D=1`. This is compatible:
both are lower bounds on one fixed gap. The target spatial frequencies
are `n_j=N0 B^j`, so BCS uses `kappa=N0`; velocity frequencies may be
arbitrary measurable clock functions. At each mark the cosine Fourier
measure has variation at most `epsilon<a0`. Smooth disjoint profiles
do not change this bound.

Therefore, under `P`, for every buffered clock interval
`J subset (s0,S)`, the law of `(s,Y_s)` has a real spatial density
`rho_J` satisfying

    int_J int_R rho_J(s,y)^2 dy ds<=C_J.                (REO5.1)

For any deterministic planar Lebesgue-null set `N`,

    E_P int_J 1_N(s,Y_s)ds=0.

The nonnegative path integral is consequently zero P-almost surely,
and path-law equivalence makes it zero Q-almost surely. Increasing
countably many buffered intervals covers every clock time strictly
after the birth. Thus the pasted reciprocal law Q has absolutely
continuous spatial spacetime occupation as well.

The conclusion is uniform AC in the usual measure sense, but this
argument does not assert an unweighted L2 density under Q. One may
also retain a bounded positive path weight `W=min(Z_S,1)`; because
`W dQ<=dP`, its weighted reciprocal occupation has the L2 bound
REO5.1. If an auxiliary target continuation was appended, conditional
expectation of W over that continuation gives a bounded positive
weight on the original stopped prefix with the same weighted
occupation conclusion.

The uniform entropy additionally gives quantitative small-set UI.
Augment by an independent uniform clock time on J. If a set has
target probability `p<1`, binary relative entropy yields

    Q(set) <= [C(S-s0)+log 2]/log(1/p).

By REO5.1, its target probability is at most
`C_J^(1/2)|set|^(1/2)/|J|`. This supplies a modulus tending to zero
for the Q clock occupation on every fixed buffer. It is not silently
upgraded to a power or an L2 norm.

## REO6. Swap the coordinates back to original physical occupation

Before the original cone exit, `dt=R_s ds` and
`1/v_+<=R_s<=1/v_-`. For any deterministic null set `N` in original
`(t,x)` space, its swapped set `{(s,y):(y,s) in N}` is also null.
The exact change of variables gives

    int_(birth)^(stop) 1_N(t,X_t)dt
       =int_(s0)^(clock stop) R_s 1_N(Y_s,s)ds=0

almost surely under the original law, by REO5. The appended target
was used only after the original stop, so this identity concerns
the unchanged original prefix. Boundedness of R pays the weight.

Thus the original mean spatial spacetime occupation up to first cone
exit is AC, locally after the birth, for ANY actual solution of the
ASH state kernel. On buffered regions it also admits a bounded
positive equivalent path weight giving an L2 occupation density,
by the preceding paragraph and the same bounded R factor.

Fixed earlier starting states, arbitrary initial mixtures, and
stopping-time births are all permitted: condition on the birth past,
apply the statement for its fixed initial parameters, and integrate.
The BCS bound is uniform over initial phase probabilities; AC itself
needs only the conditional zero-null-set conclusion. Finite clock
horizons can be increased to cover any finite original positive-
velocity prefix.

## REO7. Coarea identifies the remaining exceptional line levels

On a positive-cone prefix every path is strictly increasing in x.
Write `T_x` for its first subsequent hit of level x and `kappa` for
the first cone exit. The ordinary one-dimensional change of variables
gives, for nonnegative test functions,

    E int_(birth)^kappa phi(t,X_t)dt
       =int dx E[1_(X_birth<x<X_kappa)
                            phi(T_x,x)/V_(T_x)].       (REO7.1)

Finite horizon or upper-level stops can be included before applying
the formula. Endpoint choices affect only a Lebesgue-null set of x.
The inverse velocity weight lies between `1/v_+` and `1/v_-`.

By REO6, the left occupation measure is AC in `(t,x)`. Disintegration
of REO7.1 therefore shows that for Lebesgue-almost every line level x,

    Law(T_x ; hit before cone exit)

is absolutely continuous in physical time. The bounded positive
inverse-velocity weight does not change its measure class. This is
a statement about the fixed stopped law (or any specified birth
cohort); the exceptional null set of levels may depend on that law.

The prescribed focal level H can still be exceptional, exactly as
ASH proves. Hence the new full stable line-trace counterexample does
NOT create singular spacetime occupation on a positive measure set
of line locations. Within this smooth sparse-shell family, even
arbitrary allowed focal-clock placement cannot do so once B also
satisfies BCS. The carrier mechanism remains confined to exceptional
levels, although those levels can be dense.

To obtain a target-relevant occupation pathology one would have to
leave this paid sparse-target/equivalent-reciprocal framework, for
example by changing the frequency complexity or the mark regularity
so the preceding implications no longer apply. No such actual
construction, and no classical Holder failure, is asserted here.
