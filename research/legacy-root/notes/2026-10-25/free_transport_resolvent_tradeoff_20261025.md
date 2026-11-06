# Free-transport averaging: an exact density-coercivity tradeoff

Date: 2026-10-25. Author: `/root/kinetic_abp`, following the free-transport
resolvent proposed by `/root`. Status: author-checked auxiliary probe. This
is not a counterexample to projected occupation, to the signed time-integrated
transport premise AT, or to the target estimate.

## FRT1. The bounded transport corrector

Work in one spatial and one velocity dimension. Write

    S_tau(x,v)=(x+tau v,v),
    E(f)=int m(x) J_(r(m(x)))(pi_x) dx,
    r(m)=r_* (1+m)^(-theta),   0<theta<=1/(sigma+2),
    J_r(pi)=int int psi((v-w)/r) pi(dv)pi(dw).

Here 0<=psi<=1 is a smooth even plateau bump, equal to one on a neighborhood
of zero and supported in a fixed bounded interval. All masses below are one,
so 0<=E<=1. Spatial convolution commutes with S_tau; the following calculations
apply equally to the convolved law used in APC.

For a nonnegative integrable weight a, put

    F_a(f)=int_0^infinity a(tau) E(S_tau f) dtau.       (FRT1.1)

If a is absolutely continuous, tends to zero at infinity, and has finite
variation, integration by parts gives the pure transport derivative

    D_T F_a(f)=-a(0)E(f)-int_0^infinity a'(tau)E(S_tau f)dtau,
    |D_T F_a(f)|<=a(0)+int |a'|.                      (FRT1.2)

For a(tau)=exp(-tau), this is F_a-E, bounded in absolute value by one.
The same statement follows by Stieltjes integration for a bounded-variation
weight. This is a legitimate bounded transport corrector; its collision
coercivity is the issue tested next.

## FRT2. Exact sheared collision first variation

Take the admissible constant stable kernel k(w)=lambda |w|^(-1-sigma).
Let the initial underlying law be a point mass at (0,0), and use the positive
spatial convolution

    rho_delta(x)=c_A delta^(-1)(1+x^2/delta^2)^(-A),
    f_delta(x,dv)=rho_delta(x) dx delta_0(dv),
    A>max(1/2,1/(2theta)).                           (FRT2.1)

The exponent A is fixed, independent of delta. In particular E(f_delta)=1.
After free transport the unperturbed law is unchanged. A velocity jump w
at source position y, followed by S_tau, is received at (y+tau w,w).

At a positive monokinetic spatial density m, the first variation of mJ_r
in a receiving velocity direction w is 2psi(w/r(m))-1. The derivative of
the adaptive radius contributes zero because J_r(delta_0)=1 for every r.
Consequently the sheared collision first variation is exactly

    C_tau(delta)
      =-2lambda int rho_delta(y) int
          [1-psi(w/r(rho_delta(y+tau w)))]
                         |w|^(-1-sigma) dw dy.       (FRT2.2)

This identity can first be read for a finite jump cutoff, where it is an
ordinary derivative of the smooth quadratic-over-mass functional. For each
fixed delta its integrand vanishes for all sufficiently small |w|, uniformly
in y and tau, since rho_delta<=c_A/delta and psi has a plateau. Thus the
displayed collision first-variation expression has an unambiguous cutoff
limit. No rough-kernel integration by parts, density of a projected law,
or inverse spatial flow map enters this calculation.

Formula FRT2.2 also follows directly by adding the incoming variation
rho_delta(x-tau w)delta_w and subtracting the outgoing variation
rho_delta(x)delta_0, then changing variables x=y+tau w. The coefficient
1 from total mass cancels exactly. The original, unaveraged enhanced
collision scale is

    int rho_delta(x)(1+rho_delta(x))^(theta sigma) dx
                          asymp delta^(-theta sigma). (FRT2.3)

Both comparison constants are independent of delta in (0,1/2).

## FRT3. Positive time averages lose the concentration scale

Fix 0<=beta<1 and suppose

    0<=a(tau)<=C_a tau^(-beta) for 0<tau<1,
    a is supported in (0,1).

A bounded weight on (0,infinity), with finite integral, obeys the same
beta=0 estimate below by using its supremum for the small-jump part and
its integral for the large-jump part. There is a fixed w_0>0 such that

    0<=-int a(tau) C_tau(delta)dtau
       <=C [ ||a||_1 + C_a delta^e ],
    e=(1-theta)(1-beta)-theta sigma.                 (FRT3.1)

Constants may depend on the fixed bump, A, beta, r_*, theta and sigma.

Proof. Choose c_psi>0 with psi=1 on [-c_psi,c_psi]. On the nonzero part
of FRT2.2, |w|>=c_psi r(rho_delta(y+tau w)). Hence, after reducing w_0,
for |w|<=w_0 one has

    rho_delta(y+tau w)>=c |w|^(-1/theta),
    |w|>=c delta^theta,
    |y+tau w|<=R_delta(w)
       :=C delta^(1-1/(2A)) |w|^(1/(2A theta)).      (FRT3.2)

For every fixed y and w, the last condition restricts tau to an interval
of length at most 2R_delta(w)/|w|. Since tau^(-beta) is decreasing, its
integral over any such interval in (0,1) is at most

    C_beta [R_delta(w)/|w|]^(1-beta).

Integrating rho_delta(y), whose mass is one, gives

    small-jump loss
      <=C C_a delta^((1-1/(2A))(1-beta))
         int_(c delta^theta)^w0
          w^((1/(2A theta)-1)(1-beta)-1-sigma) dw
      <=C C_a delta^((1-theta)(1-beta)-theta sigma).

The final integral is dominated by its lower endpoint because
A>1/(2theta). The remaining |w|>w_0 contribution is bounded by C||a||_1.
This proves FRT3.1.

The power is not merely an upper-bound artifact. If
a(tau)>=c_a tau^(-beta) for sufficiently small positive tau, restrict
FRT2.2 to |y|<=delta, w in [K delta^theta,2K delta^theta], and
0<tau<c delta^(1-theta), with fixed K large and c small. The receiving
point then stays in a fixed multiple of the spatial core, while K makes
psi vanish there. This gives

    -int a(tau) C_tau(delta)dtau >=c delta^e.         (FRT3.3)

For a bounded weight and theta<=1/(sigma+2), e is strictly positive.
The entire averaged collision first variation therefore stays bounded,
whereas FRT2.3 diverges. In particular the exponential resolvent cannot
retain APC's original superlinear density coercivity with structural
constants, even at this constant-kernel monokinetic state.

For every beta<1 the ratio of the right side of FRT3.1 to FRT2.3 tends
to zero. At theta=1/(sigma+2),

    e=[1-beta(1+sigma)]/(sigma+2).                   (FRT3.4)

Thus a singular integrable weight with beta>1/(1+sigma) can retain a
weaker divergent concentration cost. This observation does not close AT:
such a weight has infinite variation at zero, so FRT1.2 gives no bounded
transport derivative. The cancellation needed to define its derivative
is an additional, unproved kinetic estimate.

## FRT4. Allowing scale-dependent bounded-variation weights

For any nonnegative bounded weight a, the same beta=0 calculation gives

    averaged collision loss
       <=C ||a||_1+C ||a||_infinity delta^(1-theta(1+sigma)). (FRT4.1)

When ||a||_1 is uniformly bounded, increasing the height of a near zero
can increase the small-jump gain. However the elementary transport bound
in FRT1.2 is at least of the order of that height: for an integrable
bounded-variation weight, ||a||_infinity<=a(0)+TV(a). The enhanced
delta-dependent small-jump contribution in the displayed upper bound,
per unit of this transport bound, is therefore at most

    C delta^(1-theta(1+sigma)),

which tends to zero in APC's admissible range of theta. The separate
large-jump term C||a||_1 remains; its ratio to the transport bound need
not tend to zero. A naive absorption
using only FRT1.2 and this positive averaging cannot close the density
estimate. This is an obstruction to that particular absolute-bound
argument, not a theorem excluding more delicate signed correctors,
time-integrated cancellation, or another bounded observable.

The surviving question is whether a singular or signed transport
corrector can retain the smaller concentration power in FRT3.4 while
paying its transport derivative through actual-law structure. Neither
the calculation above nor the instantaneous transport spike answers it.
