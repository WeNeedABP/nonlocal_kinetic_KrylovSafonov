# Independent audit of TAR36: tilted annular receiving preservation

Date: 21 November 2026. Auditor: `/root/height_particles`.
Candidate: `../notes/current_tilted_annular_receiver_preservation.md`.
Frozen source: `c17a4055ed514a31647d993d8132926d4b9b04d2`.

**Verdict: NO_GAP_FOUND in the stated auxiliary estimate.** The
normalized posterior activity and height localizations remain open.
No complete-current comparison, stopping-time receiving trace,
or native construction compatibility is added by this audit.

I read the complete candidate. I authored ARC36 and several of
the earlier height/kernel inputs, so this is an independent
reconstruction of TAR's NEW concentration, incoming, and excess
calculations, not an independent review of those antecedents.

## 1. Ratio concentration on the fixed annulus

The positive ratio r attains a maximum on the closed annulus.
The stated segment convention makes the logarithmic gradient
bound usable even near the inner boundary. In a ball of radius
c/(1+L) around a maximizer, r is at least a fixed fraction of
its maximum. The intersection with the annulus has volume at
least C(1+L)^(-d), including both boundary cases. On the fixed
annulus the stable density and the original row have positive
uniform lower and upper bounds. Consequently

    I_1>=c r_max(1+L)^(-d),    I_2<=r_max I_1,

and T2 follows. No derivative or continuity of k is required.

## 2. Actual incoming mass and natural physical scaling

The expansion g(Y)/g=1+2delta+delta^2 is exact for the true
receiving height. Dropping only the nonnegative quadratic term
and applying Cauchy--Schwarz on the original joint mark/height
measure gives the I_2 factor in T4. The substitution w=rho xi
contributes rho^sigma=h to the normalized height activity and
rho^(-sigma)=h^(-1) to the physical incoming mass. Both factors
are present with the correct signs and powers.

The incoming mass is nonnegative, so clipping the lower bound
at zero is valid. Combining with T2 proves T5. If a_copy<=lambda/4,
the sending-g incoming integral for that auxiliary row is at
most one quarter of the original I_1 integral. An error of at
most one half therefore leaves at least twice that copy incoming
mass, exactly as stated. This is only an incoming comparison;
the outgoing, tangent, compensator and other mark terms remain.

## 3. Hard-cap noise range

HLS's logarithmic score bound holds at every normalized output.
On the fixed mark annulus, the actual physical mark induces a
bounded normalized phase displacement. Applying the score bound
along its nearby segments gives T7 with constants retaining the
fixed cap and coordinate map. This proves T8.

For |Z|<=h^(-N) and a/g<=M, the error is bounded by a constant
times sqrt(h M)[1+log(1/h)]^(d/2), which tends to zero. The
bound is therefore genuinely stronger than a bounded-output
ratio estimate, while keeping the same actual receiving law.

In the final orientation paragraph, the score s is interpreted
as the score pulled back by the ACTUAL normalized mark map.
With rho=h^(1/sigma) and the unreflected cap-c convention, it is
s=-c^(-1)grad_V log p(Z), rather than an unscaled grad_V.
This is the interpretation making log r_h=s.xi+O_A(1) literal;
T7 already retains this fixed factor in its constants. The
author was informed of this notation precision.

## 4. Nonnegative full-current excess

From JRC's exact minimum, A_*/(gB)=b(H)(A_*/c). Since
b(H)<=epsilon(Q+1), the bound in T9 is exactly

    (Q+1)[log Q-1+log(1+M_h/Q)+1/e].

The bracket is nonnegative, and its boundary-minimizer branch
is included. On the annulus, R(Y)=B'g(Y)+cY-A_* is bounded
below by the actual incoming term minus A_*. Integrating T9
costs at most Lambda nu(A) times that bound. T5 supplies the
incoming lower estimate. Finally the total excess is itself
nonnegative, which justifies the outer positive part in T10.

The full original even row is retained for the separate conjugate.
Only its nonnegative actual excess is restricted to the annulus.
There is no incorrect application of an even-row theorem after
subtracting a noneven selected channel.

At fixed finite H, the annular directional cap supplied by HLC
has I_1 growing at least exponentially in the pulled-back score,
while M_h grows at most linearly. Thus the normalized scalar
minimum in T10 is negligible compared with I_1 when the activity
error tends to zero. The note correctly makes both limits explicit
and refuses uniformity over drifting sending heights or posterior
carriers.

The exact unresolved term is the actual source ratio a/g under
the shrinking Brier posterior, together with the sending Q in
T10. The finite absolute activity reserve and the polynomially
distant noise range do not provide that normalization.

