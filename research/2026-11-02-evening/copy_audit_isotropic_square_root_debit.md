# Independent audit of the isotropic response score and square-root debit

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated fixed-hidden-shear scope.

Read `entropy_isotropic_response_score_and_square_root_debit.md` in full,
frozen Git blob `48f6228e9edf6cab51a74cec0c63f7f47f6112f8` (ISR).
This strengthens the outgoing frozen response estimate; it does not
supply its changing-shear amplitude telescope.

## Entire-row response score

At unit isotropic stable scale, bounded-shift comparability and the
relative Hessian bound pay the |w|<=1 second difference by
C |w|^2 p_1(x). For |w|>1, its stable density is bounded by a constant
times g(w)=(1+|w|)^(-d-sigma). The two shifted terms are therefore
bounded by g*g(x). In the split |y|>=|x|/2 or |x-y|>=|x|/2, the large
factor is at most C g(x) and the other is integrable. Thus g*g<=C g
with no missing far-field region. The unshifted term has finite mark
mass. Scaling gives the factor a^(-1) exactly, for every even signed
testing row with the stated upper envelope.

The spatial integral of the absolute response is finite, so its mean
vanishes by Fubini and translation invariance. This is a property of the
independent isotropic observation. The note correctly does not transfer
it to a vertical response of the anisotropic full kinetic kernel.

## Hidden-row half-noise representation and subtraction

For each fixed hidden state the actual row is a translation-invariant
operator on the noise variable. It therefore acts on either independent
half of p_a=p_(a/2)*p_(a/2). The response score may depend on the entire
hidden state, including the initial label, but its conditional mean
given that state and the first half-noise remains zero. This justifies
both ISR5 and subtraction of (2I A(Y)-A(Y)^2) times that score.

The resulting identity

    T=E[s_H(N2)(b(O)-A(Y))(2I-b(O)-A(Y))]

has the stated sign and no posterior-refitting error. Independence of
N2 gives E[I-A(Y)|Y,N2]=0. Hence the two relevant errors are orthogonal,
R=E(I-A)^2+e, and

    E(2I-b-A)^2=4E(I-A)^2+e=4R-3e.

Cauchy--Schwarz proves the absolute square-root response bound. It
does not require I to be a function of the hidden projected position,
nor a density for that hidden position. Bounded binary labels cover
the actual application directly; the note states the appropriate
response-pairing convention for its more general square-integrable case.

## Kinetic scaling and exact remaining scope

In the outgoing projection, the genuine residual row in the spatial
increment u has upper envelope Lambda h^sigma |u|^(-d-sigma), while
the observation amplitude is a_h=A h^(1+sigma)/(1+sigma). Their ratio
is structural times h^(-1), giving

    |T_out(t,h)|<=C h^(-1) sqrt(R_out(t,h)e_amp(t,h)).

All physical marks are included, and the absolute value is outside
the complete signed response, as claimed. No state-dependent kernel
has been substituted for the additive observation.

The half-amplitude experiment keeps X+hV fixed. Consequently the debit
is not the outgoing information difference between h/2 and h. ISR
correctly retains this obligation. Its improved exponent one half
is critical for PST's global logarithmic rate and would be summable
with the stronger local rate only after a genuine same-law amplitude
budget and the necessary spatial localization are proved. This audit
does not certify either missing transfer or the original Holder target.
