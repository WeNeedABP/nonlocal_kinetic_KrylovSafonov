# Velocity-enlarged barriers separate forecast fibres for a pure spatial pair

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary native geometry and exact source scaling. Independent
audit requested. The source/communication gate remains open.

The complete small-floor barrier note
`root_small_floor_barriers_and_two_colour_contact_compactness.md`,
`dbcd04ebd430f3ff726be9009ba895f32bc24c99`, and its exact native
provenance were read. The complete earlier ASP32 v1.1,
`../../2026-11-19-morning-continuation/notes/root_anisotropic_sharp_pair_and_transport_cost.md`,
`81937b2426d543c5bb749bc8b05e5bb20326e6cc`, and TBS32,
`../../2026-11-19-morning-continuation/notes/alternative_time_buffered_shear_barrier_cost.md`,
`805d311ff023252a3e10cafc36f35854335ac514`, were also reopened.
ASP enlarges POSITION to select a nearly velocity pair and retains its
large transport debit. This note enlarges VELOCITY for an ALREADY PURE
SPATIAL pair. It neither selects such a pair from a general bad pair nor
removes the cost of changing the original sharp normalization.

## 1. Exact births and all-order original source

Put q=1+sigma and use the global native profile U with unit d0^alpha
same-time modulus and anchors

    z0=(0,0), z1=(e,0), |e|=1, U(0,z_i)=i,
    d0(x,v)=(|v|^8+|x|^(8/q))^(1/8).

This is an additional geometric specialization of the saved native
class, not a claimed general reduction. Fix the small-floor function
ell_delta of the input note, with ell_delta>=log r, ell_delta(1)=0,
and ell_delta>=-c_delta. For L>1 define

    r_L(x,v)=(L^8|v|^8+|x|^(8/q))^(1/8),
    B_L(x,v)=exp(alpha ell_delta(r_L(x,v))).          (V1)

Since r_L>=d0, B_L majorizes the original sharp modulus. Both anchor
displacements still have radius exactly one; their barrier values are
exactly one. The floor remains exp(-c_delta alpha).

The source scaling can be checked without a rough derivative estimate.
Let D_L(x,v)=(x,Lv). For J_a w=(a w,w),

    B_L(z+J_a w)=B_1(D_L z+J_(a/L)(Lw)).             (V2)

Changing variables w to Lw in the COMPLETE stable integral yields

    int |delta^2_(J_a w) B_L(z)|nu(dw)
                  <=C alpha L^sigma A_sigma(delta), (V3)

uniformly for bounded a and all z, at the same fixed alpha ceiling as
the small-floor note. This retains the entire receiving tail. The
material derivative satisfies

    |v.grad_x B_L(x,v)|<=C alpha/L,                  (V4)

because Lv is the velocity in the original B1 bound. Thus the
future-predicted original test used in B6 of the input gives globally

    U(t,z)<=B_L(z-z0)+C_L alpha t,
    1-U(t,z)<=B_L(z-z1)+C_L alpha t,                 (V5)

on each fixed bounded time strip, with C_L<=C_delta L^sigma after
absorbing the fixed structural tuple. There is no change of the actual
original law. Define

    g0^L=(U-1+B_L(z-z1)+C_L alpha t)/alpha,
    g1^L=(B_L(z-z0)-U+C_L alpha t)/alpha.             (V6)

They are globally nonnegative, have exactly zero own births, and obey
the full original-row source bound

    (T+L_original)g_i^L<=S_L,
    S_L<=C_delta L^sigma.                           (V7)

If necessary enlarge C_L once to cover the source and the future
comparison. The classical inward correction, residual divided by alpha,
and original cutoff tail are precisely the ones in the input native
construction. At every fixed L,delta and alpha they are passed in the
declared j-first order.

## 2. A gap on every common forecast fibre

Fix |c|<=C_f and two original points

    z^i=(a_i-c v_i,v_i),       |a0-a1|<=eta.

Write R0=r_L(z^0-z1), R1=r_L(z^1-z0),
M=max(R0,R1), and D=d0(z^0-z^1). Since |v_i|<=R_i/L,

    D<=|v0-v1|+|a0-a1-c(v0-v1)|^(1/q)
      <=epsilon_L,eta max(1,M),
    epsilon_L,eta=2/L+(2C_f/L)^(1/q)+eta^(1/q).     (V8)

No bound on the original velocities, the forecast positions or U's
derivatives is used. Suppose epsilon_L,eta<1. The sharp native modulus
and V6 imply, with the favorable time correction dropped,

    alpha[g0^L(z^0)+g1^L(z^1)]
             >=B_L(z^0-z1)+B_L(z^1-z0)-1-D^alpha.  (V9)

If M>=1, the larger barrier equals M^alpha and the other is at least
exp(-c_delta alpha). By V8 the right side is at least

    (1-epsilon_L,eta^alpha)M^alpha
                         +exp(-c_delta alpha)-1
      >=1-epsilon_L,eta^alpha-c_delta alpha.

If M<1, both barriers are at least exp(-c_delta alpha) and D<=epsilon.
Combining the cases gives the ALL-POINT estimate

    g0^L(t,z^0)+g1^L(t,z^1)
       >=(1-epsilon_L,eta^alpha)/alpha-2c_delta.     (V10)

For fixed L,eta,C_f, its right side tends to
`log(1/epsilon_L,eta)-2c_delta` as alpha decreases. The argument
did not expand an unbounded radius in alpha; the displayed finite-alpha
inequality is uniform over every original point and every allowed c.

In particular eta=0 gives separation on each common forecast fibre.
For C_f fixed and L large its gap is of logarithmic order in L. A small
fixed eta also gives a whole forecast-ball exclusion. This calculation
does not need the quantitative velocity cone theorem: the stronger
velocity barrier creates the strict ratio directly.

For any prescribed finite native height H, first choose L sufficiently
large and then eta sufficiently small so
`log(1/epsilon_L,eta)>2H+2c_delta+1`. At sufficiently small alpha,
two opposite original points of height at most H cannot have forecasts
within eta. These parameters are all fixed before the classical limits.

## 3. The low forecast infimum is attained and source-valid at fixed stage

For fixed alpha>0, define the unpenalized forecast observable

    U_i^L(t,Y)=inf_v g_i^L(t,Y-cv,v).                (V11)

On a bounded forecast strip and bounded c, as |v| tends to infinity,
the ordinary opposite-anchor radius is `(1+o(1))|v|`, whereas r_L is
`(L+o(1))|v|`. The original ordinary-barrier future comparison gives

    g_i^L >=[B_L-B_1]/alpha+(C_L-C_1)t.             (V12)

Choose C_L>=C_1. Thus V12 is coercive for fixed alpha. In fact if
L is chosen so that `log L` exceeds H by a fixed margin, the radius
containing every strict contact of height at most H can be chosen
independently of small alpha: for sufficiently large |v|, fixed a_L>b_L>1
with a_L/b_L close to L give

    [B_L-B_1]/alpha
       >=|v|^alpha(a_L^alpha-b_L^alpha)/alpha
       >=log(a_L/b_L),                              (V13)

where the last inequality uses |v|>=1 and b_L>=1. The choices a_L>b_L
are fixed before alpha. This supplies a one-colour low-contact compact
on bounded forecast strips, rather than inferring it from a missing
opposite-colour witness.

At a fixed original classical stage, the source of V11 follows from
the literal contact receiver `(Y,v)->(Y+cw,v+w)`, which leaves its
original x unchanged. An added Moreau penalty `Q|Y-A|^2` in the forecast
coordinate preserves that exact contact comparison, because both Y and
A shift by cw. Its low contacts are source-valid in the compact just
proved. The chosen Q must still make its contact forecast errors smaller
than eta in V10. No assertion about an unconstructed rough-row law is
made by this geometric note.

## 4. The source price is retained

The hidden-velocity ambiguity is therefore removed in this specialized
pure-spatial geometry, at a fixed native height. This does NOT close the
source gate. The certified gap grows as log L, whereas the genuine
normalized original source in V7 grows as L^sigma. Neither source
vanishes by taking the original classical index large.

For c(t)=T-t and a unit spatial entrance separation, the natural
forecast clock is of order T^(1+sigma), while the unconditional source
debit is S_L T. At a focus bounded away from the strip, the forecast
clock is instead of order T, but the known source/height ratio still
contains L^sigma/log L and the structural communication constants.
No strict source/communication inequality is proved here.

For a pair with unequal anchor velocities, V1 generally changes the
opposite-anchor radius and its birth value. Its normalized correction
is not zero and may be of logarithmic order in L. It must be included;
this note does not extend the zero-birth claim to that situation.

The exact target remains open. The useful new conclusion is the
finite-alpha uniform fibre gap V10, together with its honest full-tail
source price and fixed-stage contact compactness.
