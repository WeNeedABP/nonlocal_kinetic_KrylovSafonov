# A positive backward Galilean current at the sign-test endpoint

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivation, author checked; independent review requested.

This integrates the receiving parameter before applying the generator.
It therefore avoids the unproved absolute |V-u|^(-sigma) charge in FGR's
formal beta=0 limit. The result is a positive compensated current, not joint
clock overlap or a joint phase BV theorem. All original jumps are retained.

## SGC1. Backward physical clock and the integrated sign observable

Use elapsed time r, physical time S_r=s_0-r>=0, and dX_r=-V_r dr.
Before a stop tau<=T, assume |V_r|<R and the full increment-even kernel

    lambda |w|^(-1-sigma)<=K_r(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2.

This is the same actual stopped-Dynkin interface as PWR/GPR. The physical
clock is absolute and common to the two labels in any proposed comparison.
Let H be a smooth compactly supported probability density in [-r_*,r_*],
with r_*<R. Write D=R+r_*. Let xi_r=exp(-integral_0^r h_l dl), with any
predictable 0<=h<=q, and let psi be a nonnegative BV clock weight.

For a smooth compactly supported F(y), set

    A_F(s,x,v)=integral H(u)F(x-us)sign(v-u)du.

Although sign is discontinuous, A_F is a legitimate smooth velocity test:

    partial_v A_F=2H(v)F(x-vs),
    partial_vv A_F=2H'(v)F(x-vs)-2sH(v)F'(x-vs).

It is bounded by ||F||_infinity, including at velocity-exit overshoots.
Its backward transport term is exactly

    (-partial_s-v partial_x)A_F
                   =-integral H(u)|v-u|F'(x-us)du.   (SGC1.1)

## SGC2. The even small-jump flux is positive

Fix an increment cutoff L>0, used only to split the calculation; no jumps
are deleted. At each actual source state define the nonnegative integrable
kernel

    B_r(z)=2 1_(|z|<L) integral_(|z|)^L
                                  (w-|z|)K_r(w)dw. (SGC2.1)

It may be infinite at z=0, a Lebesgue-null point. Tonelli gives

    integral B_r(z)dz
       =integral_(|w|<L) w^2 K_r(w)dw
       <=C_sigma Lambda L^(2-sigma).                (SGC2.2)

For any smooth compactly supported Phi(u), the exact integrated sign
identity is

    integral Phi(u)L_(|w|<L)[sign(v-u)]du
                      =integral B_r(u-v)Phi'(u)du.  (SGC2.3)

This notation denotes the generator of the already integrated smooth
test, not a pointwise generator of sign at v=u. To verify it, the even
second difference integrated against Phi equals

    2 integral_0^w [Phi(v+a)-Phi(v-a)]da
      =2 integral_0^w integral_(-a)^a Phi'(v+z)dz da.

Tonelli/Fubini and the w^2 integrability yield SGC2.3. For
Phi(u)=H(u)F(x-us), it becomes

    L_(|w|<L) A_F
       =integral B_r(u-v)H'(u)F(x-us)du
          -s integral B_r(u-v)H(u)F'(x-us)du.        (SGC2.4)

The remaining |w|>=L contribution is a signed F-source with measure norm
at most C_sigma Lambda L^(-sigma): A_F is bounded and the large-jump rate
is finite. In particular it is retained exactly as a bounded tail source.

## SGC3. Positive compensated BV and endpoint reset law

Define measures on y by

    M_psi=E integral_0^tau xi_r psi(r)
                 integral H(u)|V_r-u| delta_(X_r-uS_r)du dr,

    Q_(S psi)=E integral_0^tau xi_r psi(r)S_r
                 integral B_r(u-V_r)H(u)delta_(X_r-uS_r)du dr,

and N_psi=M_psi+Q_(S psi). Since S_r>=0 and psi>=0, all three measures
are nonnegative. Their masses are finite by the bounded source velocities,
bounded physical clock, and SGC2.2.

Stopped Dynkin for xi_r psi(r)A_F(S_r,X_r,V_r), using SGC1.1 and
SGC2.4, shows that the distributional derivative D_y N_psi is a finite
measure, with

    ||D_y N_psi||_TV <= 2||psi||_infinity+TV(psi)
       +[q+C_sigma Lambda L^(-sigma)
          +C_sigma Lambda L^(2-sigma)||H'||_infinity]||psi||_L1.
                                                               (SGC3.1)

The two endpoint terms cost at most 2||psi||_infinity. The BV clock and
hazard terms use |A_F|<=||F||_infinity. The H' term is paid by SGC2.2.
There is no derivative of the original coefficient, no inverse-velocity
moment, and no endpoint velocity moment in this estimate.

Consequently N_psi has a nonnegative BV density n_psi satisfying

    ||n_psi||_infinity <=(1/2)||D_y N_psi||_TV.       (SGC3.2)

This follows by the same mollification/vanishing-at-infinity argument as
PWR. Since M_psi<=N_psi, the ordinary p=1 ray pressure has a density
m_psi with 0<=m_psi<=n_psi. Its density is therefore bounded, but its
derivative is NOT proved to be a finite measure by this domination.

For the actual first-reset intensity

    j_1(r,v,u)=q a(r)|v-u|H(u)/D,

the total hazard is at most q and j_1<=A K with the usual
A=q||H||_infinity D^(1+sigma)/lambda. Its Galilean Y marginal is
(q/D)M_a. Thus SGC3 provides a bounded-density endpoint reset observation
for every sigma<2. The standard compatible marked likelihood cap is
allowed as a pre-reset stop, with the triggering reset retained and every
receiving mark admitted. The same bound then applies to the capped law.

If S_r>=s_a>0, a crude bounded-density estimate for M alone also follows
directly by u-coarea and costs 1/s_a. The signed estimate above instead
controls the POSITIVE COMPENSATED BV measure N, with constants uniform
as s_a decreases to zero. It should not be mistaken for new clock affinity.

## SGC4. Exact joint phase current and its cone

Retain u as a coordinate and let M,Q,Q_S denote the joint measures on
(y,u) defined above, omitting the integration over u in their notation.
For a smooth F(y,u), the same observable gives the collision term

    integral B_r(u-v)[H'(u)F+H(u)partial_u F
                                   -S_r H(u)partial_y F]du.

Therefore the joint current

    J=(M+Q_S,-Q)                                    (SGC4.1)

has distributional divergence a finite signed measure bounded by the
right side of SGC3.1. The H'-source and the retained large-jump source are
part of that divergence. No absolute value is applied before the signed
receiving-parameter cancellation.

These joint measures are absolutely continuous in (y,u) in the bounded
source geometry. For each path the map (r,u)->(X_r-uS_r,u) is Lipschitz,
with Jacobian absolute value |V_r-u|. Its critical set u=V_r has zero
dr du measure. The defining source weights, including B_r(u-V_r), are
integrable in dr du by SGC2.2. The area formula, followed by averaging,
therefore gives absolute continuity; it does not give a uniform joint
density bound or joint BV.

There is a uniform oblique-current bound when S_r is in [s_a,s_b] with
s_a>0. Choose L>2D. The lower stable bound implies

    B_r(z)>=b_0>0 for |z|<=D,

where b_0 is structural (integrate w in [3D/2,2D], for example). Thus
Q>=(b_0/D)M as measures. Writing N=M+Q_S, one obtains

    [D/b_0+s_b]^(-1) N <= Q <= s_a^(-1) N.          (SGC4.2)

So the joint current is (N,-aN) for a measurable scalar a in a fixed
positive interval. This is an actual-law derived current, not an arbitrary
coarse drift. Its coefficient a is a conditional ratio and need not agree
under the two labels merely because their microscopic kernel is common.

## SGC5. The remaining clock issue

The sign in SGC3 is specific to backward physical time with S>=0. A forward
transport calculation gives M-Q_t instead and loses the positive domination.
Changing the physical origin is legitimate only with the matching Galilean
coordinate X-u(S-origin); use an origin no later than the record clocks.

Neither one finite-divergence phase current nor its scalar BV projection
gives joint clock overlap. For clock weights 1 and S the two current rows
have determinant

    Q M_S-M Q_S + Q Q_(S^2)-Q_S^2.

The final covariance term is nonnegative, but the mixed M/Q term has no
established sign. In particular a positive symmetric tensor must not be
inferred from the displayed current without an additional argument.

The next positive question is whether the actual near-extremal solution
energy supplies a signed estimate for these derived currents or their
conditional clock covariance. SGC supplies a lawful endpoint cancellation;
it does not replace that remaining estimate.
