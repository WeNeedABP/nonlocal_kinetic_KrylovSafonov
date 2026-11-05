# A many-copy fractional inverse-spread barrier with a terminal bound

Date: 2026-10-25. Author: `/root/uniform_switching`, following `/root`'s
negative-power extension of MLS and terminal ODE observation.
Status: complete auxiliary candidate, author checked; whole review requested.
This uses fixed coordinate blocks. Spatially selected rank-block fluxes
remain open and no target conclusion is asserted.

## MFS1. Pointwise barrier

Use the all-dimensional coordinate-jump setting of
`many_copy_log_spread_20261025.md`, blob
`d215f17d5a2ab14e4aa4fe0927ea0865eb0db749`. Fix any beta in (0,1), for
example beta=1/2. There are structural N and c>0 such that, uniformly in
epsilon>0 and every current configuration,

    L[-R_epsilon^(-beta)]
          >=c lambda N R_epsilon^(-beta-sigma).      (MFS1.1)

Only single-coordinate-block jumps, zero symmetric drift, no continuous
martingale part, and the full even stable bounds are required. Coefficients
may depend on all blocks and their predictable history; independence of
their current velocities is not assumed.

Keep MLS's a_N, t and c_i(omega). Put q=beta/2. The exact centered increment
of the negative power is

    Delta_i=R_epsilon^(-beta) D_beta(c_i,t),
    D_beta(c,t)=2-(1+t^2+2ct)^(-q)-(1+t^2-2ct)^(-q). (MFS1.2)

We prove a good-direction positive bound and a uniform bad-direction
integrable negative bound, then count bad blocks exactly as in MLS.

## MFS2. Uniformly positive good directions

At c=0,

    D_beta(0,t)=2[1-(1+t^2)^(-q)]
                 >=a_beta min(t^2,1),
    a_beta=min(q 2^(-q), 2(1-2^(-q)))>0.

For |c|<=1/2 the denominators are at least (1+t^2)/2. If
S_beta(c,t)=2-D_beta(c,t), then S_c(0,t)=0 and

    0<=S_cc(c,t)
       <=B_beta t^2(1+t^2)^(-q-2),
    B_beta=8q(q+1)2^(q+2).

Taylor's formula and t^2(1+t^2)^(-q-2)<=min(t^2,1) imply that, for

    c_0^2=min(1/4,a_beta/B_beta),

one has, at all jump radii,

    D_beta(c,t)>=(a_beta/2)min(t^2,1)  if |c|<=c_0.  (MFS2.1)

In particular such a direction has no negative contribution. Call block i
good if c_i,max<=c_0. MLS2.2 implies that at most
M_beta=ceil(2/c_0^2) blocks are bad. The annulus 1<=t<=2 gives each good
block the generator lower bound

    lambda g_(d,sigma,beta) a_N^sigma R_epsilon^(-beta-sigma),
    g_(d,sigma,beta)
       =(omega_(d-1)a_beta/(4sigma))(1-2^(-sigma))>0.  (MFS2.2)

## MFS3. Integrability of every bad block

For all |c|<=1, D_beta is smooth with uniformly bounded second derivative
in t on |t|<=1/2; it and its first derivative vanish at t=0. Thus
(D_beta)^-<=C_beta t^2 there. On 1/2<=t<=3, the elementary bound
1+t^2+/-2ct>=(1-t)^2 gives

    (D_beta(c,t))^-<=2|1-t|^(-beta).

The right side is integrable around t=1 precisely because beta<1. For
t>=3 both inverse powers are at most 2^(-beta), so D_beta>=0. Hence a
finite constant b_(d,sigma,beta), independent of c and epsilon, bounds
one half of the radial stable integral of the negative part. Near zero
this uses sigma<2; all other integrals are finite by beta<1. Every bad
block therefore contributes at least

    -Lambda b_(d,sigma,beta) a_N^sigma
                                  R_epsilon^(-beta-sigma).

Choose an integer N>=2 satisfying

    N>=2 M_beta[1+Lambda b_(d,sigma,beta)
                              /(lambda g_(d,sigma,beta))].

The sum over good and bad blocks is then at least
lambda g_(d,sigma,beta)N/2 times
a_N^sigma R_epsilon^(-beta-sigma). Since a_N>=1/sqrt2, this proves
MFS1.1 with an explicit structural c. The singular line obstruction at
the inverse first power beta=1 is not used or ignored: the proof deliberately
stays in beta<1.

## MFS4. Uniform terminal inverse moment for actual fixed blocks

Let the existing nonexplosive joint process have the above coordinate-only
generator, with any initial configuration or distribution. For fixed
epsilon, Y_epsilon=R_epsilon^(-beta) is bounded and smooth, and its jump
generator is bounded by a constant depending on epsilon. Thus bounded-test
Dynkin gives an absolutely continuous y_epsilon(t)=E Y_epsilon(V_t) with

    y_epsilon'(t)
       <=-c lambda N E Y_epsilon^(1+sigma/beta)
       <=-c lambda N y_epsilon^(1+sigma/beta).        (MFS4.1)

The second inequality is Jensen. No endpoint velocity moment is needed.
Solving this scalar differential inequality proves, for every t>0,

    E R_epsilon(V_t)^(-beta)
       <=[c lambda N(sigma/beta)t]^(-beta/sigma).

Monotone convergence as epsilon decreases gives

    E R(V_t)^(-beta)<=C t^(-beta/sigma),             (MFS4.2)

uniformly over the initial law and all allowed predictable coefficients.
In particular the full fixed block has zero probability of exact zero
spread at positive deterministic times. This is stronger than a logarithmic
endpoint identity and avoids an unconditional scalar-slab estimate.

For kernels retained only below a jump radius J, the pointwise proof remains
valid on R_epsilon<=a_N J/2, since its good annulus is retained and deleting
negative bad contributions only improves their lower bound. MFS4.2 is
asserted here only for the full bounds at all increments; a local generator
inequality alone is not substituted into the global ODE.

At a velocity jump, a spatially rank-selected block has unchanged membership,
so MFS1.1 applies to its instantaneous collision contribution. But changing
spatial ranks adds separate rearrangement terms. Such a selected process
does not automatically meet MFS4's fixed-coordinate generator hypothesis.
Neither its terminal inverse moment nor a rank entropy inequality follows
without controlling those terms. This exact distinction remains essential.
