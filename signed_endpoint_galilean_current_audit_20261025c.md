# Independent audit of the integrated-sign backward Galilean current

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen source, provenance and scope

The complete source `signed_endpoint_galilean_current_20261025c.md`,
authored by `/root/solution_overlap`, was independently read and
reconstructed at Git blob `7540ebce62b34e188d41aa0c0a4dadaff125c4c8`.
No source edits were made. The review uses the actual stopped-Dynkin
interface stated in SGC1 and the previously reviewed PWR/GPR compatible
first-reset construction. It does not assert existence of an arbitrary
new raw infinite-activity law beyond those interfaces.

**Verdict: NO_GAP_FOUND**, unchanged. The signed test yields a positive
compensated scalar BV measure, a bounded-density first-reset projection,
and an absolutely continuous finite-divergence joint phase current in
the stated backward-clock geometry. It does not yield joint BV, common
conditional clock coefficients, clock overlap, or a target theorem.

## SGC1--2: exact signs and the integrable collision kernel

Differentiating the integrated sign before applying the generator gives

    A_v = 2 H(v) F(x-vs),
    A_vv = 2 H'(v) F(x-vs)-2s H(v) F'(x-vs).

It is therefore a legitimate smooth bounded velocity test, including
at exit overshoots, although sign by itself is not such a test. Since
`(-partial_s-v partial_x)(x-us)=u-v`, multiplying by `sign(v-u)` gives
the negative pressure term `-H(u)|v-u| F'`. There is no reversed
physical-time sign in SGC1.1.

For fixed actual source state and w>0, the integrated second difference
is exactly

    2 integral_0^w [Phi(v+a)-Phi(v-a)] da
      =2 integral_0^w integral_(-a)^a Phi'(v+z) dz da.

Integrating this identity against K(w) and interchanging the finite
signed integral using its `C w^2` bound gives

    B(z)=2 1_(|z|<L) integral_(|z|)^L (w-|z|)K(w)dw,
    L_<L A = integral B(u-v) Phi'(u)du.

In particular B is nonnegative, and direct integration in z gives

    integral B(z)dz = 2 integral_0^L w^2 K(w)dw
                    = integral_(|w|<L) w^2 K(w)dw.

This is finite for every sigma<2. The possibly infinite value at z=0
does not alter any receiving-parameter integral. Substitution of
`Phi=H F(x-us)` gives the stated H' source and the negative `s B H F'`
term. No pointwise generator of sign or absolute inverse-velocity
charge is used.

The full tail remains in the calculation. Explicitly its F-source has
receiving density

    H(u) integral_(|w|>=L)
       [sign(v+w-u)-sign(v-u)] K(w)dw,

whose absolute integral is at most `2 integral_(|w|>=L)K(w)dw`.
Thus the tail estimate has the stated `C_sigma Lambda L^(-sigma)`
size without discarding original jumps.

## SGC3: Dynkin, BV and the reset interpretation

With the nonnegative clock weights and S>=0, the entire coefficient of
`-F'` is `N=M+Q_S`. Its mass is finite: M costs at most `D ||psi||_1`,
and Q_S costs at most
`s_0 ||H||_infinity C_sigma Lambda L^(2-sigma)||psi||_1`.
The stopped Dynkin formula for `xi psi A` has two bounded endpoint
terms, the clock variation term, the hazard term and exactly the two
collision sources above. Their absolute values reproduce SGC3.1,
including its factor `2||psi||_infinity` and its absence of a source
velocity derivative or terminal velocity moment. BV clock weights
follow by the usual bounded-variation approximation of the deterministic
clock and distributional passage; representatives at isolated times do
not affect the occupation measures.

A finite nonnegative measure N whose distributional derivative has
finite variation has a BV density n. For completeness, mollify N: the
smooth integrable nonnegative densities have variation at most
`||D N||` and vanish at both infinities. Each therefore has maximum at
most half its total variation. Local BV compactness and the measure
limit give `||n||_infinity <= ||D N||/2`. Since `0<=M<=N`, M has a
density m bounded by n. Domination alone does not control Dm; the
source correctly makes no such assertion.

For `j_1=q a |v-u|H(u)/D`, with the reset switch `0<=a<=1`, the total
hazard is at most q. On the receiving support, `|v-u|<=D`, so

    j_1/K <= (q ||H||_infinity/lambda)
                |v-u|^(2+sigma)/D
           <= q ||H||_infinity D^(1+sigma)/lambda.

The original-path Cox representation of the first reset has survival
xi formed with this actual hazard; its Y projection is `(q/D)M_a`.
The identification presumes the PWR/GPR stopping convention stated in
SGC: all H-marks at an active reset are admitted, a triggering reset is
included, and the pre-reset cap/domain stop does not impose a
receiving-dependent rejection rule. It is a subprobability observation,
not a normalized conditional receiving law. This is the needed scope
for the capped statement. The scalar BV estimate itself permits any
stopping time in the stated Dynkin interface.

## SGC4: joint divergence, area formula and cone

For F(y,u), the differentiated receiving integrand is

    B [H' F + H F_u - S H F_y].

Combined with transport, this is minus the derivative pairing of
`J=(M+Q_S,-Q)`, plus the same finite sources. The second component's
negative sign is necessary and correct. Applying the previous bounds
to tests with `||F||_infinity<=1` proves finite signed divergence,
not separate finite derivatives of the two densities.

Before the bounded-source stop, X is Lipschitz in elapsed time even
though V can jump. For each path, the map

    (r,u) -> (X_r-uS_r,u)

is Lipschitz and has Jacobian magnitude `|V_r-u|` almost everywhere.
Its critical set has dr du measure zero by Fubini. The weights of M,
Q and Q_S are integrable in dr du by the uniform B integral. The area
formula implies that the preimage of any Lebesgue-null target set has
zero weighted integral: away from the critical set its Jacobian is
positive, and the critical set itself is null. Restrict to r<tau and
extend X Lipschitz beyond tau if necessary. Averaging proves joint
absolute continuity without claiming any uniform bound for its density.

If L>2D and |z|<=D, the interval `[3D/2,2D]` in the B integral has
`w-|z|>=D/2`; the stable lower bound gives
`B(z)>=c_sigma lambda D^(1-sigma)=b_0>0`. Consequently
`Q>=(b_0/D)M`. The other ingredients are `s_a Q<=Q_S<=s_b Q`, so

    Q >= N/(D/b_0+s_b),       Q <= N/s_a.

This proves the cone statement as a Radon--Nikodym ratio. Such a ratio
is a conditional statistic of the actual path occupation; a common
microscopic kernel does not force it to agree for different starts.

## SGC5: clock and covariance limitations

Forward transport changes the pressure contribution's sign relative to
the small-jump flux, giving M-Q_t rather than the positive compensated
measure. A shifted physical origin must be used in both S and the
Galilean coordinate, as the source states.

For clock weights 1 and S, the rows are

    (M+Q_S,-Q),       (M_S+Q_(S^2),-Q_S).

Their determinant is exactly
`Q M_S-M Q_S+Q Q_(S^2)-Q_S^2`. The last two terms form the
nonnegative conditional variance numerator under Q; the mixed M/Q
term has no general sign. Products here are of the joint densities
whose existence was established above. No positive tensor or overlap
conclusion follows from these identities alone. No repair is requested.
