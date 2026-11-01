# Two actual Gaussian marks isolate a spatially hidden velocity innovation

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete auxiliary candidate; independent reconstruction requested.
This develops the same-source loop idea beyond the one-mark separation in
OPS. It preserves both original marginal laws, exactly fixes the two-mark
ballistic spatial sum, and gives a quantitative information bound at positive
spatial observation width. Raw observation still has an unproved stability
step; the target remains unresolved.

## TGI1. Actual law and a finite scalar Gaussian channel

Use CPK's one fixed conservative actual law, with X'=V, no continuous
velocity martingale, zero symmetric-truncation drift, and an even predictable
jump density bounded above by Lambda|w|^(-d-sigma). Assume the lower bound
lambda|w|^(-d-sigma) at least on 0<|w|<R_*, where R_*>0 is fixed. Thus this
note also applies after the inherited bounded-large-jump suppression.

Choose a sufficiently small structural kappa>0. For every small r>0 the
even density

    J_r(w)=kappa r^(-sigma) gamma_(r^2 I)(w)
                                      1_{|w|<R_*}             (TGI1)

is dominated by the actual row. Indeed its ratio to the stable lower
density is at most
`(kappa/lambda) sup_z gamma_I(z)|z|^(d+sigma)`, which is finite. Its total
rate is

    q_r=kappa r^(-sigma) Z_r,
    Z_r=P(|G_d|<R_*/r) ->1.                                  (TGI2)

Mark actual jumps with independent fresh seeds and acceptance probability
J_r(w)/K_t(w). These seeds do not enter the original path or control.
The selected marked process has deterministic compensator J_r(w)dw dt.
It is consequently a Poisson random measure relative to the augmented
original filtration. Its future increments are independent of that
filtration's past; the remaining physical process can and generally does
respond to its past selected marks.

For completeness, the finite-rate counting exponential for a deterministic
mark test is a true martingale (bounded deterministic intensity gives all
exponential moments). Its conditional Laplace functional after any
deterministic time equals the Poisson functional. A monotone class gives
the marked independent-increment assertion. This is a joint conditional
law statement, not merely an equality of expected rates.

## TGI2. Conditioning the selected future does not tilt the remainder row

Remove the selected jumps from V and call the remaining velocity process
M. It retains zero symmetric-truncation drift; no global first moment or
untruncated martingale property is assumed. Its predictable jump density
is K_t-J_r, still even and bounded above
by the original stable upper bound. There are no simultaneous selected and
remaining jumps. Starting at any deterministic source time s, conditioning
on the COMPLETE future selected marked clock through s+h preserves these
remaining truncated-martingale/compensator identities.

Here is a proof of the conditioning step. Let L be a bounded nonnegative
functional of the selected clock in (s,s+h], and let
Y_t=E[L|F_t], s<=t<=s+h. Because future selected increments have their
deterministic Poisson law conditional on F_t, Y is the usual selected-clock
Doob martingale: it has no continuous martingale part and jumps only at
selected times. For any localized compensated remaining-jump test N,

    [N,Y]=0.

The product formula therefore makes NY a local martingale. Localization
and boundedness of L prove the corresponding compensated identities under
the probability weighted by L. This applies to every bounded predictable
remaining-jump test, not only to M itself. Approximation by clock cylinders
and disintegration prove the assertion for almost every selected clock.
The same argument permits a bounded F_s-measurable multiplier; hence the
statement is conditional on the source history as well.

In particular the ordinary symmetric small-/large-mark proof gives,
uniformly in this conditioned clock and source history,

    P( sup_(0<=u<=h)|M_(s+u)-M_s| > z
                          | source history, selected clock )
                             <= min(1,C h z^(-sigma)).         (TGI3)

The row itself can depend on the retained physical history. Revealing the
selected clock does not make that row deterministic or additive. It only
preserves its actual compensator and its pathwise upper bounds.

One may also justify (TGI3) directly under every bounded clock tilt L:
the remaining large-mark counting compensator has the same deterministic
upper bound, and the remaining small-mark martingale has the same bounded
quadratic compensator. The maximal estimate under each such tilt implies
the asserted conditional bound by testing all nonnegative L.

## TGI3. Sample one ordinary carrier source and two separated selected marks

Let S be the fixed bounded-velocity carrier from PCR,

    S={(t,x,v):(t,x) in E, |v|<=B, n(t,x).v=c(t,x)},
    rho=dt Law(X_t,V_t),   M_S=rho(S)>0,

with E inside an interior time strip with fixed endpoint margin eta.
The source is an ordinary occupation point (s,X_s,V_s) in S; it is not
manufactured by a new receiving measure. Let h=a r^sigma<=eta.

In its future interval (s,s+h], condition on the selected-clock event A_r,a:

- exactly one selected jump in (s+h/8,s+h/4];
- exactly one in (s+3h/4,s+7h/8];
- no other selected jump in (s,s+h];
- the normalized two marks G_1=W_1/r, G_2=W_2/r satisfy
  |G_1|^2+|G_2|^2 < (R_*/r)^2.

The final restriction is only needed for the bounded-jump setting. It is
invariant under every orthogonal transformation of the 2d-dimensional
Gaussian pair and implies each separate mark lies in its retained ball.
Conditioned on it, (G_1,G_2) has the standard 2d Gaussian law restricted
to this radial ball. Its law tends in total variation to the unrestricted
Gaussian pair as r decreases to zero.

By the deterministic selected-clock law, for every source history

    P(A_r,a | F_s)=p_r(a)
       =exp(-q_r h) (q_r h/8)^2 tau_r,
    tau_r=P(|G_(2d)|<R_*/r)/Z_r^2 ->1.                       (TGI4)

For every fixed a>0, p_r(a) is bounded below by a positive constant for
all small r. Uniformly for small a it is comparable to a^2. The actual
normalized source/continuation probability is

    E_(r,a) F
      = [M_S p_r(a)]^(-1)
         E integral 1_S(s,X_s,V_s)1_(A_r,a) F(path,s) ds.      (TGI5)

All its paths are original paths. Its source marginal is exactly
rho restricted to S, normalized by M_S, since (TGI4) is independent of
the source. No future-dependent function is inserted into a source
compensator formula.

## TGI4. Fixed-a Borel return and a slow diagonal

The terminal measure of (s+h,X_(s+h),V_(s+h)) under (TGI5) has the
elementary domination

    endpoint_(r,a) <= [M_S p_r(a)]^(-1) rho.                  (TGI6)

For a nonnegative test this follows by discarding the two indicators in
(TGI5) and changing variables t=s+h in the time integral. The source
measure is bounded by rho/M_S. Thus both marginals are uniformly
integrable relative to the SAME finite phase occupation rho for fixed a.

At the two selected jumps the velocity increments are r times a tight
Gaussian pair. Between and after them the actual remainder obeys (TGI3).
Hence for fixed a the source/endpoint coupling concentrates on the phase
diagonal as r tends to zero. For example, for a fixed epsilon>0,
the remainder supremum exceeds epsilon with probability at most
C h epsilon^(-sigma), while each selected mark tends to zero in
probability. Position displacement is the integral of the actual velocity,
and the incoming velocity is bounded by B.

Approximate any fixed bounded Borel g by bounded continuous functions in
L1(rho), and use the two fixed-a L-infinity marginal bounds before taking
the r limit. This proves

    E_(r,a)|g(s+h,X_(s+h),V_(s+h))-g(s,X_s,V_s)| ->0.          (TGI7)

Take g=1_S and the finitely many components of n, extended boundedly off
E. Along r_j=4^(-j)r_0, choose a_j down to zero sufficiently slowly by
the fixed-a block diagonal argument. Then, with h_j=a_j r_j^sigma,

    P_(r_j,a_j)(endpoint in S) ->1,
    n(s+h_j,X_(s+h_j))-n(s,X_s) ->0 in probability,            (TGI8)
    sup_(0<=u<=h_j)|M_(s+u)-M_s|/r_j ->0 in probability.       (TGI9)

The last assertion is separate from Borel approximation: (TGI3) bounds
its failure at fixed threshold epsilon by C a_j epsilon^(-sigma).
There is no uniform-in-a claim in (TGI6); the diagonal respects its
deteriorating constant. As in PCR, the blocks can be lengthened to retain
sum_j a_j=infinity if desired, without changing (TGI8)--(TGI9).

## TGI5. Orthogonal Gaussian coordinates and an exact skeleton reflection

Let tau_1,tau_2 be the two selected times and define the remaining-time
fractions

    theta_i=(s+h-tau_i)/h,
    e=(theta_1,theta_2)/sqrt(theta_1^2+theta_2^2),
    e_perp=(-e_2,e_1),
    A=e_1 G_1+e_2 G_2,
    B_*= -e_2 G_1+e_1 G_2,
    c_theta=e_1-e_2.

The separated time bands give a structural c_*>0 such that
c_theta>=c_*. The selected marks contribute exactly

    selected position = h r sqrt(theta_1^2+theta_2^2) A,
    selected velocity = r[(e_1+e_2)A+c_theta B_*].            (TGI10)

The orthogonal involution (A,B_*) -> (A,-B_*) preserves the exact
conditioned radial Gaussian mark law, for every admitted pair of times.
It preserves the clock event, the source marginal, and the selected
spatial sum. Disintegrating the original conditional futures over this
skeleton and pairing it with the reflected skeleton therefore gives two
EXACT original (TGI5) marginal laws. Their leading terminal positions
agree, while their selected terminal velocities differ by
2r c_theta B_*.

Their respective remainder positions are each o_P(hr) by (TGI9). This
is a genuine source-preserving cancellation of the ballistic mark
displacement; it is not a narrow-tube conditioning with vanishing mark
probability. The only selected-clock probability loss is already paid
in (TGI4)--(TGI6).

## TGI6. A hypothetical carrier reconstructs the hidden scalar innovation

Write source z=(s,x), incoming velocity v, and n_0=n(z). Let the visible
source/clock/spatial-sum label be

    L_j=(s,x,v,theta_1,theta_2,A).

The terminal time s+h_j and n_0 are determined by this label. Define
the scalar hidden innovation

    Z_j=n_0.B_*.

Under the untruncated Gaussian pair, Z_j is standard normal independent
of L_j: the selected Gaussian coordinates are independent, rotational
invariance handles the source-dependent unit n_0, and the source/time
law is independent of these future marks. In the retained-ball version,
this joint independence statement has an error tending to zero in total
variation, because its radial truncation probability tends to one.

At the exact terminal spatial point Y_j=X_(s+h_j), define whenever
the BASE point (s+h_j,Y_j) belongs to E,

    Zhat_j(L_j,Y_j)
      = (1/c_theta) [
          {c(s+h_j,Y_j)-n(s+h_j,Y_j).v}/r_j
                                -(e_1+e_2)n_0.A ].           (TGI11)

Assign zero when that base point is outside E. Use fixed Borel versions
of n,c on E (or Borel extensions with that same convention). Thus the
estimator is a Borel function of the displayed label and exact spatial
endpoint only; its definition does not test the unobserved V_(s+h_j).
The high-probability carrier-return event is used only to prove its
accuracy. On that event, carrier membership
identifies c(s+h,Y) with n(s+h,Y).V_(s+h). Insert the exact velocity
decomposition (TGI10), then use (TGI8)--(TGI9). Since A and B_* are
tight and c_theta is bounded below,

    Zhat_j(L_j,Y_j)-Z_j ->0 in probability.                    (TGI12)

Only an o(1) normal error is required: it multiplies the O(r_j) selected
velocity increment before division by r_j. No rate of continuity of the
center c is used. This is the specific gain from subtracting the incoming
velocity and retaining the shared Gaussian spatial sum as a label.

The exact endpoint spatial position, meanwhile, equals

    Y_j = y0_j(L_j)+R_j,
    y0_j=x+h_j v+h_j r_j sqrt(theta_1^2+theta_2^2) A,
    R_j=integral_0^(h_j) [M_(s+u)-M_s]du.                    (TGI13)

Thus the carrier would recover a continuous Gaussian innovation from a
remainder satisfying R_j/(h_j r_j)->0 in probability. Its physical time
and the incoming source state remain part of the exact experiment.

## TGI7. Raw conditional information must diverge

Use conditional mutual information in the extended nonnegative sense.
For every fixed integer m>=2 partition a standard normal into m
equal-probability intervals, and let Q_m be the resulting finite
quantizer. The vanishing radial-truncation error gives

    H(Q_m(Z_j)|L_j) -> log m.

From (TGI12), continuity of the Gaussian distribution at the finitely
many quantizer boundaries gives
`P(Q_m(Zhat_j)!=Q_m(Z_j))->0`. The elementary finite-alphabet entropy
bound therefore gives

    H(Q_m(Z_j)|L_j,Y_j) ->0.

By conditional data processing,

    liminf_j I(Z_j;Y_j|L_j) >= log m.

As m was arbitrary,

    I(Z_j;Y_j|L_j) -> infinity.                              (TGI14)

This statement does not assume finite differential entropies. The proof
uses only finite quantizations and the explicit Gaussian prior. It is a
conditional consequence of the hypothetical positive carrier, not a
general upper or lower information theorem for all actual laws.

## TGI8. Every positive relative observation width has a quantitative cap

Let C_d be an independent standard d-dimensional Cauchy vector with
density q(z)=c_d(1+|z|^2)^(-(d+1)/2). For any delta>0 observe

    Y_j^delta = Y_j + delta h_j r_j C_d.                       (TGI15)

The following bound holds WITHOUT the hyperplane-carrier inference:

    I(Z_j;Y_j^delta|L_j) <= C a_j delta^(-sigma).              (TGI16)

It is valid for the original two-selected-mark experiment before taking
any limit. Constants depend only on the stable upper bound, d,sigma,
and the fixed channel conventions, not on the row's measurable feedback.

First, translations of q satisfy

    D(q(.-u)||q) <= C_d log(1+|u|^2).                        (TGI17)

For |u|<=1 this follows by differentiating the translation entropy at
zero: its first derivative vanishes because integral grad q=0, and the
Hessian of log q is uniformly bounded. Thus D<=C|u|^2. For |u|>=1,
`1+|z+u|^2<=2(1+|z|^2)(1+|u|^2)` gives a bound by a constant times
log(1+|u|^2). Combining the two ranges proves (TGI17).

Second, (TGI3), valid even after the complete selected skeleton is
fixed, implies after averaging any unrevealed part of that skeleton

    P(|R_j|>h_j r_j z | L_j)
                            <= min(1,C a_j z^(-sigma)).        (TGI18)

The tail integral identity and 0<sigma<2 yield

    E log(1+|R_j/(delta h_j r_j)|^2)
      = integral_0^infinity [2u/(1+u^2)]
                       P(|R_j|>delta h_j r_j u)du
      <= C a_j delta^(-sigma)
              integral_0^infinity u^(1-sigma)/(1+u^2)du
      <= C_sigma a_j delta^(-sigma).                         (TGI19)

This uses no finite velocity variance or untruncated stable second
moment. The integral is finite at zero because sigma<2 and at infinity
because sigma>0.

Finally condition on L_j, subtract its known center y0_j, and compare
the noisy endpoint channel with the reference noise law. The entropy
chain rule and (TGI17) give

    I(Z_j;Y_j^delta|L_j)
       <= I(R_j;R_j+delta h_j r_j C_d|L_j)
       <= E D(q(.-R_j/(delta h_j r_j))||q).

The first inequality is conditional data processing, since the added
noise is independent. The second follows by subtracting the nonnegative
entropy of the output marginal from the joint entropy relative to the
chosen reference noise. Apply (TGI19) to obtain (TGI16).

In particular one may choose delta_j down to zero with
`a_j delta_j^(-sigma)->0`, for example delta_j=a_j^(1/(2sigma)). Then

    I(Z_j;Y_j^delta_j|L_j) ->0, while the hypothetical carrier
    requires I(Z_j;Y_j|L_j) ->infinity.                       (TGI20)

These facts are compatible. A Borel carrier field is not assumed stable
under this spatial observation; noisy endpoints need not remain on its
support. Replacing Y_j by Y_j^delta_j inside (TGI11) is precisely the
unproved step and is not performed.

## TGI9. Relation to previous gates and precise remaining action

OPS's one-mark same-source experiment has asymptotically disjoint labeled
base laws. TGI removes that leading displacement by a measure-preserving
two-Gaussian skeleton reflection. It proves an exact conditional hidden-
innovation gate, with a matching quantitative noisy-channel cap. No
same-source total-variation overlap of the RAW residual endpoint laws is
claimed.

The SDK/SKI information estimates concern an auxiliary bridge past given
an actual mark endpoint. They do not bound the present channel from an
orthogonal finite-mark innovation into the FUTURE PHYSICAL spatial
remainder. Substituting one for the other would reverse/change the
conditioning experiment.

A sufficient next result would transfer a fixed finite quantization of
the reconstruction in (TGI12) through some delta_j satisfying the cap
condition in (TGI20), with the SAME source/clock/spatial-sum label retained.
Even one nontrivial finite quantization with asymptotically successful
noisy reconstruction would contradict (TGI16). Alternatively one may
bound the raw residual channel directly using the common-field/source
structure. Neither assertion is established by this note.

The new claims are actual original-law identities and conditional
reductions, not a classical solution proof or an admissible counterexample.
All sources and the exact target remain unchanged.

## Inspected supporting files

- carrier_packing_dynamic_roughness.md: actual law, carrier, and upper
  stable maximal estimate.
- direct_palm_carrier_return.md and its independent audit: fixed-law
  common-marginal Borel approximation and block-diagonal selection.
- carrier_packing_opposite_palm_secants.md: the previous source-retaining
  sign-pair experiment and its exact short-time separation.
- ../2026-10-30-second-window/clock_reduced_nonbirth_clock_entropy.md:
  actual clock-conditioning interfaces; TGI2 supplies its own finite
  scalar-channel orthogonality proof rather than importing another clock.
- ../2026-10-30-second-window/bridge_spectral_kernel_information_capacity.md:
  precise auxiliary-versus-physical channel distinction in TGI9.
