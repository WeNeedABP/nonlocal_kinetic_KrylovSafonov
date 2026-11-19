# Independent audit: actual-velocity centered own envelopes

Date: 2026-11-19. Auditor: `/root/adjoint_duality`.

Reviewed source: `../notes/mollification_actual_velocity_centered_own_envelopes.md`,
Git blob `e3d6739e9df49ca7627dc86da13137b719e9e7fb`.

The complete JSE and OEG sources cited there were read, together with
the SCM32 smoothing argument and the already audited own-envelope
conditional-Jensen construction. The audit concerns the new auxiliary
source and law extension, not the historical native gate or an
unrestricted regularity theorem.

Result: **NO_GAP_FOUND in the stated buffered, stopped, fixed-classical-
stage scope.** Original source validity, literal tails, true exit
values, and the finite-annulus actual-law construction remain required.

## 1. Contact geometry and exact penalty cancellation

At fixed forecast output, differentiating `a-c(t)v` follows velocity v
because `c'=-1`. The envelope derivative therefore uses the original
kinetic derivative, with no derivative of a selected minimizing contact.
The local compactness and time-Lipschitz conditions stated in the source
justify this at the common differentiability points.

For a physical jump, translating both output and contact by `(cw,w)`
preserves the original contact position and both quadratic penalties.
The two literal competitor inequalities give precisely `d-a=D>=0`,
where D is the sum of the two receiving gaps. The gaps are at most
`2M` at the bounded stage, so their large tails are integrable. At
Alexandrov points their small-mark integrability follows from the
contact identity, original classical curvature, and output second
differentiability. The Hessian-measure argument supplies the local
source-space L1 passage before smoothing.

The scalar source estimate can be checked without a case omission.
Writing `m=(Lambda+lambda)/2`, its maximal left side is

    -m D+(Lambda-lambda)|d|/2-Lambda|a|/2.

After subtracting the asserted right side of (V5), this becomes

    (Lambda/2-lambda/4)(|d|-|a|-D)<=0.

Thus the source truly has no velocity-penalty debit; both original
absolute curvature and complete receiving gaps remain favorable.

## 2. Phase smoothing in the forecast chart

The envelope is semiconcave with metric `Q|dY|^2+B|dV|^2`, and the
physical jump has squared metric length `(Qc^2+B)|w|^2`. This gives
exactly K and the factor two in (V6). A fixed convolution kernel in
these coordinates commutes with the output time derivative and, at
each time, the fixed jump direction `(cw,w)`. There is no missing
transport commutator.

The SCM proof uses only the square-root metric comparison, the
one-sided jump curvature, nonnegative original receivers, and a
probability mollifier supported in the metric ball. It therefore
applies in the present 2d-dimensional phase chart with the same
exponents beta and theta_0 and with `A_Q=K`. Its mark integration
still has dimension d. In particular the full-tail bound using the
nonnegative height is retained; no nonintegrable linear tail is used
when sigma<=1.

As in SCM, the inequality is first a local L1/distributional source
inequality. Phase convolution makes it continuous in phase for almost
every physical time. Those exceptional times have zero dt occupation
under the newly constructed law. The required enlarged source buffer
must cover every sampled output and all its original active contacts.
For an essential original source, the cited JSE/OEG classical-region
truncation and literal-tail restoration must be retained; direct
evaluation at a null-set contact would not suffice.

## 3. Conditional averaging and the enlarged actual state

With the dead-record observable set to zero, the positive- and
negative-part identities for `E|a|-|Ea|` give both bounds in (V9).
The first uses `a<=2K|w|^2`; the second uses `a_-<=2V_I`.
Their stable radial split is exactly
`C Lambda K^(sigma/2)H^(1-sigma/2)`. Conditioning also over the
actual velocity does not change these scalar identities.

At fixed annulus and positive sign parameter, the proposal rate is
finite and the source observable is bounded. The conditional
Radon--Nikodym estimate used in the earlier own-envelope construction
depends on that bound, not on whether the retained label space also
contains V. It therefore applies to `(I,Y,V,alive)`; frozen stopped
values or additional deterministic source-stop records can be retained
as passive coordinates if needed. The baseline is the additive
physical Levy driver with jump `(cw,w)` in the forecast chart.

The renewal construction produces the self-consistent marginal flow
before its deterministic common row is fixed. For that fixed row the
Y process is autonomous and admits its consistent additive-baseline,
finite-proposal Markov construction. Its kinetic lift gives the same
physical jump characteristics for every tag. Dead records continue
under this same row; the original source is integrated only while
alive. No change of law under a discontinuous stopping-time weak limit
is needed.

The constant upper omitted core and tail are real parts of this
coefficient. Their one-sided source cost is bounded by (V10), with
the full envelope bound M on large marks. This fixed-annulus scope
does not assert uniqueness for an arbitrary limiting Borel row.

## 4. The height and reserve scale

Let `s0=sigma/2 in (0,1)`. From (V11), with all affine source and
approximation costs included in A, Bihari gives

    sup y<=C[A+(int_0^T K^s0)^(1/s0)].

Substituting that bound into the same nonnegative-reserve inequality
and applying Young's inequality gives the identical bound for total
reserves. Since `K=Qc^2+B`, subadditivity gives

    int_0^T K^s0
       <=Q^s0 int_0^T |c|^sigma+B^s0 T.

For either stated focus, raising this to `1/s0=2/sigma` gives
`C[Q T^(2+2/sigma)+B T^(2/sigma)]`, exactly (V13).

The concave bounded cap preserves the source upper bound by the
ordinary chain inequality for the full nonlocal generator. Its
receiving lower bound follows directly from the declared identity
below L and saturation above L. Parameters and source buffers must
be fixed before the native limits, as stated.

At `c=-t`, two identical initial Y values permit a common Y path
under the already fixed autonomous family. Their lifted velocity
increments agree and their initial velocity difference remains
constant, so their position difference is t times that constant.
This statement is compatible with label-specific stopping records
because those records do not change the common physical row.

The derived height scale does not supply the missing extraction of
native unit-sharp anchors or remove the retained normalized original
source. The source correctly separates those obligations from the
auxiliary envelope gain.
