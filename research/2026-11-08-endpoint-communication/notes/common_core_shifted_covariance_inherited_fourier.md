# Shifted covariant core overlap from the inherited Fourier theorem

Date: 2026-11-09, within the fixed window ending 06:06:28 UTC.
Author: `/root/paired_trace`. Abbreviation: SGC.
Status: proper-class bridge; independent audit requested. The general
position-dependent target remains open.

This removes GRC's requirement that the covariance origin equal the
initial-fibre time. It does not introduce a new Fourier theorem. The
needed cancellation is already proved, more strongly, in NDF/LTF.

## SGC1. Exact inputs and conclusion

The following sources were read completely at these versions:

- CCA, `common_core_actual_law_annular_receiver_budget.md`,
  `63e2d4351ff4dfb4124679ea362681a162dcccb6`.
- GRC, `common_core_galilean_row_overlap.md`,
  `ff03b2f9a8f99a6c53317aaf292426fa8a9aaa25`.
- NDF, `../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
  `0f184cb691962419934f90accfa723bed27e1a36`, and its counter/root
  audits `6c5efb72f3213cace9b093f862d74cadf1b161c6` and
  `ef27d915b8f85a4ab7ed970af3ace66ca7beb472`.
- LTF, `../../2026-10-28-continuation/coupling_time_dependent_linear_transport_fourier.md`,
  `967f32cd70df5c97f3097277d9c38ce60f505ead`, and its coupling audit
  `f1370f1ec3659db817b98c12ecdbbd9431db16eb`.
- XIH, `../../2026-10-28-continuation/position_independent_exact_holder.md`,
  `94d5aba1342b871016686e06c4137afea11b685e`.

The other checked projective theorem PGF,
`../../2026-10-30-window/cutoff_projective_borel_fourier_holder.md`,
`b42cc7aa112bac53e4c4a220dc4c9ce545d8522e`, uses a reciprocal velocity
map and a supplied Fourier coefficient representation. It is not being
invoked for the different covariance class below.

Fix `d,sigma,lambda,Lambda`, `0<sigma<2`, and a core radius `rho>0`.
Use a horizon `[0,3]`; any other fixed positive horizon can be rescaled.
Initial phase probabilities are supported in one fixed compact set.
The two labels may have different such probabilities, including the
native exact spatial fibres. No density of either initial spatial law
is assumed.

The additional coefficient hypothesis is

    k(t,x,v,w)=bar k(t,x-(t+c)v,w),                    (SGC1)

with the SAME arbitrary real constant `c` for the two labels. The row
is measurable, increment-even, and between `lambda` and `Lambda`.
The source equations and complete receiving tails are those of CCA;
SGC1 is an additional hypothesis on their ORIGINAL common row.

Conclusion: one can make CCA's common source-continuous core selection
and its actual finite-interlacing realization preserve SGC1. There is
a fixed source cylinder G, independent of `c`, coefficient modulus,
individual classical Hessians, and native index, for which the two
true-exit stopped spatial occupations have a common submeasure of mass
at least `eta_*>0`. Constants depend on the structural parameters,
`rho`, horizon and initial compact. They do not depend on `c`.

Consequently CCA's annular receiver argument rules out a native positive
profile failure family satisfying SGC1 with uniformly bounded initial
receiving heights and the original compact source bounds. This is a
proper-class conclusion. Arbitrary `k(t,x,v,w)` is not covered.

## SGC2. The precise truncated-core use of NDF/LTF

NDF and LTF are stated for a full stable lower bound. Their proof also
gives the following local-mark version. Let a consistent Markov jump
family Z have zero symmetric-truncation drift, no continuous martingale,
an even row bounded above by `Lambda_0 |w|^(-d-sigma)` everywhere, and
bounded below by `lambda_0 |w|^(-d-sigma)` for `|w|<=rho_0`. A zero row
outside a fixed core is permitted. Let `M(t)` be deterministic C1, with
uniform upper norm, lower singular value and derivative bounds. Then
for each fixed positive elapsed time `b-a`, the spatial variable

    integral_a^b M(s) Z_s ds

has a smooth density. Its derivatives of every fixed order have uniform
bounds, including after arbitrary initial mixtures. The bounds depend
on `rho_0` and the stated data, but not on source-row continuity norms
or the finite-interlacing cutoff.

Here is why no unproved full-tail replacement occurs. NDF2's maximal
bound uses only the upper row. NDF3's common receiver channel, at scale r,
uses increments at most `9r/4`. NDF4's finitely subdivided tube channels
use increments bounded by a fixed multiple of their tube radius. The
two NDF5 loops are fixed bounded paths after normalization. Thus all
positive channels in a frequency block fit inside `|w|<=rho_0` once
the kinetic frequency scale `r=|xi|^(-1/(1+sigma))` is small enough.
LTF's additional phase errors use only the deterministic bounds on M.
Its same complex-kernel composition therefore yields

    ||Q^xi_(a,b)(z,.)||_TV
       <=C exp(-c0 (b-a)|xi|^(sigma/(1+sigma)))        (SGC2)

for `|xi|` above a fixed threshold. Frequencies below that threshold
are bounded by one. Fourier inversion gives the asserted derivative
bounds. In particular, no added outer jumps, outer-row source error,
or change of the prescribed actual core law is needed.

The exact common receiver measure in NDF3 is indispensable: the
post-receiver continuation depends only on `(time,Z)`. For a general
position-dependent kinetic row this common continuation is unavailable.

## SGC3. Source selection preserving the shifted covariance

Take a fixed physical compact source K and a slightly larger physical
source collar K+, both with compact velocity projection. The collar
is chosen before the individual classical prelimit. Define

    a(t)=t+c,             y=x-a(t)v.

The original CCA core feasibility inequality for each label is

    T h_i+L_(core,k)h_i+(lambda/2)P_i
                                  <=S+beta h_i,
    beta=Lambda |S^(d-1)| rho^(-sigma)/sigma.          (SGC3)

The annular positive curvature P_i is CCA's fixed `rho<|w|<=R`
quantity. Complete-tail nonnegativity proves SGC3 from the original
row before any selection.

Fubini in `(t,y,v)` shows that for almost every `(t,y)` the one original
row `bar k(t,y,.)` is simultaneously feasible for both labels at almost
every v whose physical point `(t,y+a(t)v,v)` is in the source collar.
Classical continuity of the finite receiving expressions extends this
to every such v. At any exceptional `(t,y)`, approach by good pairs and
take a weak-star row limit. For each v whose physical point lies strictly
inside K+, it remains admissible along this approach. The limiting row
is therefore feasible for all these v and both labels; use a countable
dense set of v followed by the same continuity.

Freeze one such row at each of finitely many centres `(t_j,y_j)` covering
the image of K, and take a smooth partition in `(t,y)`. This works on
the PHYSICAL collar, without requiring a rectangular `y`-by-`v` source
domain: for a v in the fixed source velocity compact,

    [y_j+a(t_j)v]-[y+a(t)v]=(y_j-y)+(t_j-t)v.          (SGC4)

The large constant c cancels exactly. Small centre neighborhoods put
every relevant frozen source inside K+. Uniform classical continuity
there makes the convex combination satisfy SGC3 with any prescribed
fixed slack epsilon/2 on K. The covering size and its derivatives may
depend on the individual field and c. None enters the ensuing estimates.
Extend the selected row outside this compact image by the even baseline
lambda, still as a function of `(t,y,w)`.

Finally replace this selected row on `|w|<=delta` by lambda. For the
fixed classical pair the extra error is at most

    C Lambda max_i ||D_v^2 h_i||_(K+receivers)
                                      delta^(2-sigma).

Choose delta after this norm so the error is at most epsilon/2. Keep
the outer core cutoff `|w|<=rho` unchanged. The result is one common
row `hat k(t,x-a(t)v,w)` satisfying the CCA source inequality with
slack epsilon. It has additive deterministic small-mark noise and
finitely many measurable proposals on `delta<|w|<=rho`. This constructs
a consistent conservative Markov family, not merely a relaxed-control
limit. Initial labels retain their given laws. The same actual law is
used for source budgets, Fourier estimates and true-exit stopping.

## SGC4. An autonomous coordinate away from one moving zero

Under this actual law `X'=V`. Set

    Y_t=X_t-a(t)V_t.

Since `a'=1`, exactly

    dY_t=-a(t)dV_t.                                  (SGC5)

Y is autonomous: its jump row depends only on `(t,Y_t)` and its
increments are `-a(t)w`. The finite-interlacing realization in SGC3
gives a common Markov continuation for Y. It does not require uniqueness
of a separately chosen full Borel martingale problem.

Let

    J_1=[1,5/4],                J_2=[7/4,2].

For every real c, at least one of these two intervals satisfies
`|a(t)|>=1/4` at every t in it: the open `1/4` neighborhoods of the
two intervals are disjoint. Fix such a J. For each `t in J`, set
`s=t-1/16`. On `[s,t]`, a has constant sign and

    3/4 <= |a(u)/a(t)| <=5/4,      |a(u)|>=3/16.       (SGC6)

On this last block normalize by the CONSTANT terminal factor

    Z_u=Y_u/|a(t)|.

Its jump multiplier is

    |a(u)/a(t)|^sigma
      hat k(u,|a(t)|Z_u,-|a(t)|z/a(u))
                  1_(|z|<=rho |a(u)/a(t)|).          (SGC7)

It is even, has a structural upper row and a structural lower row on
`|z|<=3rho/4`. It has zero symmetric drift and no continuous martingale.
The inner additive cutoff may vary deterministically with u; its
finite-interlacing Markov realization remains literal.

The continuous position equation also gives the exact identity

    X_t=(a(t)/a(s))X_s
                -a(t) integral_s^t Y_u/a(u)^2 du
       =(a(t)/a(s))X_s+integral_s^t M_t(u)Z_u du,

    M_t(u)=-sign(a(t))[a(t)/a(u)]^2 I_d.              (SGC8)

Its singular values lie in `[16/25,16/9]`, and `||M_t'||<=20` on
the block. These bounds are independent of c and t. Conditional on
the entire state at s, the first term in SGC8 contributes only a unit
Fourier phase; Z has the common autonomous continuation just described.
Apply SGC2 on the fixed block of length `1/16`, then integrate over
the arbitrary state at s. For both labels the un-killed spatial
marginals have densities satisfying

    sup_(t in J) ||p_i(t,.)||_(C^1) <=K_1,            (SGC9)

with K_1 independent of c, delta, row modulus and source extension.
Higher derivatives are also bounded, but C1 is sufficient below.

The direct baseline class `k=k(t,v,w)` has SGC9 on the whole strip
`1<=t<=2` by NDF itself. That baseline class's original Hölder theorem
is already XIH; this is only its use in CCA's new positive-profile law.

## SGC5. Uniform hitting and a quantitative common mass

For any compact initial phase set, any bounded spatial target set,
`1<=t<=2` and every fixed `r>0`, there is

    P_(x0,v0)(X_t in B_r(z)) >= b(r)>0,              (SGC10)

uniformly over all of the preceding core laws and target centres z
in that set. This step needs no autonomous coefficient. Indeed choose
the velocity path

    gamma(u)=v0+2(z-x0-t v0)u/t^2,        0<=u<=t.

It starts at v0, is uniformly bounded and Lipschitz for the stated
compacts, and its integral is exactly `z-x0`. NDF4's actual tube
construction, subdivided until every reset mark lies below rho, gives
a uniform positive probability of `sup|V-gamma|<eta`, for any fixed
`eta<r/2`. The resulting position error is at most `2eta<r`.
The maximal bound and finite receiver-channel compensation used in
that construction remain valid for the truncated core. This is an
actual-law tube estimate, not a total-variation deduction from a
small mean-square displacement.

For clarity, SGC9 and SGC10 give a uniform meet without any claim of
a pointwise heat-kernel lower bound. Enlarge K_1 so it is at least one.
Let `b_0>0` be the uniform probability of `B_1(0)` in SGC10, and put

    a_0=b_0/|B_1|,          r_0=min(1,a_0/(4K_1)).

For every fixed t, p_0 has a point x_0 in B_1 with value at least a_0,
so it is at least a_0/2 on `B_(r_0)(x_0)`. Apply SGC10 to p_1 with
radius `r_0/2` and target centres in B_1. Its mass there is at least
some fixed b_1>0, so it has a point x_1 in that ball with value at least

    a_1=b_1/|B_(r_0/2)|.

Set `r_1=min(r_0/4,a_1/(4K_1))`. On `B_(r_1)(x_1)`, which is contained
in B_2, both densities are at least `min(a_0,a_1)/2`. Hence

    integral_(B_2) min(p_0(t,x),p_1(t,x)) dx
       >=delta_0:=|B_(r_1)| min(a_0,a_1)/2>0.         (SGC11)

All constants are uniform in t in J and in the coefficient. Fourier
inversion supplies jointly measurable density versions. Integrating
their minimum gives a common spacetime submeasure of mass at least
`|J|delta_0` before true exits are imposed.

## SGC6. Choosing the source cylinder after the un-killed overlap bound

Let the initial compact satisfy `|X_0|<=A_x`, `|V_0|<=A_v`. The global
core law is a square-integrable velocity martingale after subtracting
V_0, with

    E sup_(u<=3)|V_u-V_0|^2
       <=12 Lambda |S^(d-1)| rho^(2-sigma)/(2-sigma). (SGC12)

Choose R_v large enough that the resulting probability of
`sup|V|>=R_v` is at most `delta_0/8`, uniformly for both labels. Set
`R_x>A_x+3R_v`, and take a fixed cylinder G inside
`[0,3] x B_(R_x) x B_(R_v)` with harmless strict margins. Equivalently
use these balls directly and enlarge them slightly for the source
collar in SGC3. On `sup|V|<R_v`, position cannot leave its ball.
Thus the true first exit tau_i from G satisfies

    P_i(tau_i<=2)<=delta_0/8.                         (SGC13)

The source selector is now constructed on this fixed G and collar.
This order is legitimate: SGC9--12 are uniform over every conservative
covariant extension, and depend on neither G nor its classical modulus.
The original native compacts exhaust each such fixed G before the
native index limit. No larger domain is chosen after that limit.

Removing the paths that have exited deletes at most
`|J|delta_0/8` mass from each un-killed spacetime marginal. For any two
finite measures, removing masses e_0,e_1 decreases their meet by at
most `e_0+e_1`. The true stopped occupations therefore have a common
submeasure eta with

    eta(J x B_2)>=|J|delta_0/2=:eta_*>0.             (SGC14)

This is only a spatial projection. The conditional velocities above
eta may be different and need not have densities. They are bounded
by R_v while alive. CCA disintegrates them and uses the same receiving
velocity ball for both profiles. Choose that ball with volume greater
than `2|B_rho|`, and then choose the fixed annular outer radius R so
every receiving difference from `|v|<R_v` lies below R. CCA's common
receiving subset has fixed positive volume m.

The source supermartingale/annular-curvature estimates are rebuilt on
this SAME law, including its true exit value. With bounded initial
heights, fixed source bound and fixed epsilon, they give a bound C
independent of alpha for CCA's right-hand side. Its receiver inequality
therefore yields

    (m/alpha) eta_* <= C.                            (SGC15)

This is impossible along a native failure family with alpha tending
to zero. No spatial regularity of an earlier seed has been assumed,
and no arbitrary time shift of a physical initial fibre was made.

## SGC7. Exact scope of the progress

The arbitrary origin c has been removed within SGC1, with constants
uniform even as `|c|` tends to infinity or its moving zero crosses the
observation strip. This uses a later deterministic block where the
autonomous Y-coordinate is nondegenerate, followed by the inherited
NDF/LTF common-continuation argument.

For a general `k(t,x,v,w)`, Y has a row depending also on the hidden
physical state. Two paths received at the same Y can then have
different future coefficients. The exact common receiver measure in
NDF3 is lost. Neither the native source inequalities nor CCA currently
provide a replacement. The unrestricted authoritative target remains
unresolved.
