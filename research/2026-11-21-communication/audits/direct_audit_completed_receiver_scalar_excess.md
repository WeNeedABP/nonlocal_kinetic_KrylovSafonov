# Independent audit of CSG36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the exact scalar and declared actual-source scope.**

Reviewed complete source:
`../notes/current_completed_receiver_source_and_scalar_excess_gain.md`,
blob **`1e15da45db08bc3661f13af2582e653454f951b7`**.
No candidate edit is required for this verdict.

I reconstructed the new minimization, its envelope identity, the high-
sending-height lower bound and the original-current extraction. The DHC
weight/conjugate is an input reread in the BHC audit. My own SRP receiving
potential is treated only as the stated actual source interface C12;
this review does not independently re-audit that construction.

## Exact scalar reconstruction

The objective is

    exp(A)g(Y)/g(U)-1+b[(1+theta)Y-U]-f_U(A).

It is strictly convex and coercive on Y>=0. Its derivative equation
uses `-g'(Y)` proportional to `exp[-exp(1+epsilon Y)]`. Solving gives
`exp(1+epsilon Y)=Q+A-log(1+theta)`, with the constrained minimum at
Y=0 when that value is at most e. This proves C3 with all boundary cases.

The unique minimizer is continuous and nonincreasing in theta. The
envelope derivative is bY_theta, so integration from theta=0 proves C4
and the monotonicity bounds C5. Factoring out (1+theta) in the objective
also gives exactly

    (1+theta)f_U(A-log(1+theta))-f_U(A)+theta(1+bU),

confirming C6 independently. These formulae are nonnegative scalar lower
bounds for every TRUE Y; they do not prescribe a receiving height.

## High-height estimate and one-sided ratio condition

For theta=eta/(1+H), U>=H and the hypotheses C9,

    Q+A-log(1+s)>=Q/2,       0<=s<=theta.

The separate condition epsilon U>=2log2 makes
`Y_s>=U-log2/epsilon>=U/2`; it also ensures that the relevant Q/2 branch
lies above e. Since theta>=eta/(1+U) and U>=1, integrating the envelope
gives `G_theta>=eta b/4`. No upper restriction on A was used. The stated
larger-sender version follows in exactly the same way from U w and w_*.

## Actual extraction and normalization

The full physical product splits into the full-row scalar conjugate plus
its actual nonnegative receiving excess. The scalar conjugate is still
estimated under the COMPLETE original even row.

For C13, the excess is restricted to the UNTHINNED legal base channel
`j(V)rho(u)du`. The completed receiving source has the additional sender
factor w(H), so at each receiver the expression being added is exactly

    R_U(A;Y)+eta w(H)bY.

This convention is important: restricting the excess to `j w rho` as
well would leave a different coefficient. The candidate's C12 explicitly
declares j rho as the physical subchannel, and its displayed C13 is
correct with that base-channel extraction.

The ratio restriction is an analytic restriction of nonnegative terms
at a fixed output. It is not a replacement of the actual receiving law.
The source outside it remains nonnegative. The receiver in BOTH terms
must be the true completed U_post; an original-height-only source is
correctly excluded without a separate conversion.

On the balanced BHC bridge each colour's Euler factor integrates as E/2,
so C13's eta/4 becomes eta E/8 in C14. All selected rates and ratio-set
masses remain literal. The two colours need not share a receiver channel
for this one-colour scalar bound, whereas a separate native pair
comparison still needs its compatible common receiver.

## Scope

The stated allocation rule avoids spending the same positive excess or
source twice. Low sending heights, very negative log ratios, small far-
source rates, original-row/copy comparison, and all actual faces remain
unpaid by this lemma. It is a valid additional positive term, not a
strict normalized copy-clock discount or a complete target proof.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
