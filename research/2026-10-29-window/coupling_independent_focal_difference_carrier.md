# Independent focal differences can retain a common singular carrier

Date: 2026-10-29. Author: `/root/coupling`.
Status: author checked; independent audit requested.
This is a terminal-difference and difference-of-hit-times statement.
It is NOT an independent-population spatial-crossing theorem.

## IDC1. Sources and compatible parameter refinement

SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`, proves a uniformly mixing
one-band Floquet chain and a nonzero invariant first Fourier mean.
Its independent audit is
`coupling_audit_smooth_shell_endpoint_carrier.md`,
`f7112a112e5ebadda75593744510d6aec81b0f14`.

Write

    m = integral exp(i xi) pi(dxi,deta),    Re m <= -b < 0,

for its invariant law. In SEC's parameter choice, strengthen the
mixing tolerance before fixing L and the geometric shell gap Q:

    0 < eta <= b^2/16,
    sup_state |P_oneband^L exp(i xi)-m| <= eta/2.

Uniform Doeblin mixing supplies this fixed finite L. Apply the
same bounded C2 comparison to real and imaginary parts of the
backward terminal exponential. Increase the fixed odd spatial
base B, hence Q=B^(1/(1+sigma)), until the full other-shell error
over L cycles is at most eta/2. The estimate is exactly SEC3's
summable two-sided shell bound, with the larger fixed derivative
constant for this L. Therefore, at every sufficiently late scale,

    |E[exp(i n_j Y_H) | F_(H-L tau_j)] - m| <= eta.     (IDC1.1)

All choices are fixed once. This is a compatible refinement of
SEC's existence construction, not an assertion that a previously
chosen one-sided cosine error automatically controlled the sine.
Increasing the first shell frequency afterwards retains (IDC1.1).

## IDC2. Two independent copies give a positive difference bias

Run two independent copies of this same SEC law, from arbitrary
deterministic starting clocks s_i<H and arbitrary phase points.
Discard the finite set of scales whose windows begin before either
start. Put D_H=Y_H^1-Y_H^0 and use the product past filtration.
Independence gives the exact conditional factorization

    E[exp(i n_j D_H) | F_(H-L tau_j)] = z_1 conjugate(z_0),
    |z_i-m| <= eta.

Since |m|<=1 and |m|>=b,

    Re(z_1 conjugate(z_0))
       >= |m|^2-2|m| eta-eta^2 >= b^2/2 =: c > 0.     (IDC2.1)

Thus independence does not erase the common focal Fourier response.
The calculation uses the two-sided complex approximation, not the
generally invalid inference from two negative real parts alone.

## IDC3. One null carrier for every independent starting pair

Choose a deterministic subsequence j_l so fast that

    n_(j_l) L tau_(j_(l+1)) <= 2^(-l^2).

For a fixed beta in (0,min(1,sigma)), the usual stable maximal bound
gives finite beta moments of both velocity suprema, for every fixed
starting pair on the finite horizon. Consequently

    sum_l E |cos(n_(j_l) D_H)
              - cos(n_(j_l) D_(H-L tau_(j_(l+1))))| < infinity.

Conditioning the summable errors on the preceding window start
still gives an almost surely summable sequence. The adapted
approximants are measurable at the next window start. Subtract
their conditional means to obtain bounded martingale differences;
their averages tend to zero by the square-summable variance-over-
index-squared argument. Together with (IDC2.1) this yields

    liminf_(N->infinity) (1/N) sum_(l=1)^N
                        cos(n_(j_l) D_H) >= c, almost surely. (IDC3.1)

The set B_H on which the left side is at least c is Borel and
Lebesgue-null. Indeed, distinct positive integer frequencies are
orthogonal on [0,2pi]. The squared L2 norm of their N-term mean
is O(1/N). Apply Chebyshev and Borel--Cantelli at N=k^2; boundedness
of the summands fills the gaps between consecutive squares.
The means therefore tend to zero Lebesgue-almost everywhere on
one period, and hence on the real line.

This B_H is independent of the starting pair. Discarding a finite
prefix does not change it, and the subsequence only used the fixed
frequencies and a fixed beta. It follows that

    P(Y_H^1-Y_H^0 in B_H)=1                           (IDC3.2)

for every deterministic starting pair, and then for arbitrary
independent initial laws by mixture. Each terminal marginal is
nonatomic by original PTC, so their independent difference is
nonatomic by conditioning on either terminal variable. The entire
terminal difference law in (IDC3.2) is therefore singular nonatomic.

## IDC4. A singular component in the difference of two actual hit times

At sigma=1, choose the SHT construction with the refined fixed
parameters above:
`root_stable_singular_hitting_time.md`,
`02030a9e2c5e1eeaa7c97be22e67663623513bd3`.
HME, `root_mobius_shell_equivalence.md`,
`ac020a10563ad91c381e9dd4d28de9ecc72fdbb2`, gives a separate strictly
equivalent reciprocal path law for each copy. The product of these
two equivalences preserves (IDC3.2) on the product path space.

Each original positive-cone survival event has probability at
least 1/4. On their independent intersection the physical first
hit times satisfy theta_i=Y_H^i. Hence the difference theta_1-theta_0
has a nonzero singular nonatomic submeasure on B_H, of mass at
least 1/16. SHT's exact carried-prefix continuation preserves these
two prefixes; taking the two global laws independently gives two
actual conservative laws for the same single Borel kernel, with
independent smooth compact phase-product initial densities.

The difference is considered on the event that both hit times are
finite; no subtraction of infinite hitting times is used. The
independent restrictions of the nonatomic hit measures still have
nonatomic difference, so no atom is introduced by the carrier
transfer or by restriction to the survival events.

## IDC5. What this does not establish

The difference of two first-hit times at a fixed line is not the
first time at which the two spatial paths meet. No actual crossing
time of two independent populations is identified by this note.
In particular a reciprocal time change of their relative position
would divide both marginal rates by their relative velocity and
transform marks through that same two-state variable. Such rates
are generally no longer the sum of two independent one-state
generators. That additional independent-sum structure remains a
concrete unproved interface.

There is also no immutable spatial tag, vanishing-energy sharp
field, or classical Holder counterexample. The result only rules
out an inference that independent convolution must smooth the
focal singular hitting-time measures constructed here.
