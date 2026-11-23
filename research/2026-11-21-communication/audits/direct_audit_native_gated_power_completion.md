# Independent audit of NGP36

21 November 2026 UTC. Reviewer: `/root/direct_proof`.
**Verdict: NO_GAP_FOUND in the declared native conditional actual-pair scope.**

Reviewed complete candidate:
`../notes/particle_native_gated_power_receiver_completion.md`,
blob **`f4ca351eff04e3d9ca67568e0ff95bce361fd708`**.
No edits were requested.

The independently audited NGC36 global resolvent and the actual PMR
pair/receiver hypotheses are inputs. I freshly read DSP36's conditional
Carleson argument and reconstructed all new power/logarithmic scalar
inequalities and the finite iterate/fixed-point algebra. My SRP bounded
log-receiver antecedent is not claimed as independently reviewed here.

## 1. Conditional power-clock estimate

The base integrated rate J is continuous and has the honest stopped-tail
conditional bound K_pair. For every nonnegative adapted X, first hitting
times of levels, continuity of J, and conditional Tonelli give

    E[int X dJ | F_tau]<=K_pair E[sup X | F_tau].

For `U_t=1+S_t+2A(T-t)`, the genuine source interpretation makes U a
nonnegative supermartingale on the original finite-mean components.
Conditional weak-L1 gives

    E[(sup U)^q | F_tau]<=U_tau^q/(1-q),       0<q<1.

Combining these proves G4 with the actual original clock. It uses no
independence and no false finite first moment of the running supremum.
The stated component localization is sufficient when the entrance S is
only finite a.s.

The gated sender has the late bound
`C[log(1/h)]^{-(1-a0)}` on the native small-W part, while the complement
has the same integrable `h^(-nu sigma)` rate as NGC. Thus G5 is a genuine
vanishing stopped-tail norm for every fixed a0<1. The all-eta bounded
resolvent follows from exactly the previously audited cross-tail/early
Volterra construction, applied to this new fixed sender.

## 2. All three power-descent cases

Write x=1+h, y=1+h', r=y/x and q=a0+b-1. The actual receiving quantity
is `a0 x^q r^b`, with 0<b<=1.

If q>0, the reservoir `x^q-1` has debit
`x^q[1-q+qr-r^q]`. Its bracket grows linearly at infinity and the added
constant controls compact r and r near zero. Since b<=1, it dominates
a0 r^b up to a finite parameter-dependent constant. The resulting
remaining x^q sender term is paid by G4, while the complete concavity
debit has source at most 2qA. This proves G10.

If q<0, the bounded reservoir `1-x^q` has debit
`x^q[-qr+r^q-1+q]`. The bracket grows linearly at infinity, diverges at
zero, and is nonnegative. Since x^q<=1, its receiving bound leaves only
a constant sender term. The full bounded debit and the base count give
G13. Here -1<q<0, so the derivative of the bounded reservoir is indeed
at most -q<1.

If q=0, the logarithmic debit `r-1-log r` controls r^b up to a constant
because b=1-a0 lies strictly below one. Its original concavity budget
gives G14, including the logarithmic entrance qualification.

For the subsequent logarithmic step, q0=1-a0>0 makes
`sup_(x>=1)x^(-q0)log x=1/(e q0)`. The positive part of log r is
controlled by the bounded-reservoir bracket
`q0 r+r^(-q0)-1-q0+1`. Multiplication by x^(-q0) gives G15, and the
complete bounded debit/base count prove G16. The actual larger power
sender has not been replaced by that reservoir's derivative.

## 3. Exact finite stopping index

Starting from exponent one, each application of K lowers a positive
exponent by 1-a0. Thus the formal sequence is

    b_n=1-n(1-a0).

The first negative exponent gives a bounded result immediately. At an
exact zero exponent one obtains a logarithm, and one more application
is bounded by G16. Therefore

    N=floor(1/(1-a0))+1

is correct in both cases. For example a0=1/2 requires three applications:
the first leaves power 1/2, the second a logarithm, and the third is
bounded. All earlier powers and the possible logarithm are bounded by
`C(1+S)^a0+C`, and constants stay bounded under K by the count estimate.

These are conditional bounds on repeated operators from the SAME law.
They are used to bound one potential. The candidate correctly does not
offer their concavity debits as separately spendable reserves afterward.

## 4. Global completed source and growth

Let `R=(I-eta K)^(-1)K^N S` and define P by G19. The bounded forcing is
covered by the all-eta global resolvent. Direct telescoping gives

    eta K P=P-KS,
    P=K(S+eta P).

The finite entrance sum has a0-power growth and the last resolvent is
bounded. Under `E(1+S_a)^a0<infinity`, P_a and the actual selected completed
receiving sum are integrable. All terms are original-adapted, so the true
post-potential is not biased by the auxiliary acceptance bit. Their
cadlag versions and the resolvent construction yield the stated class-D
terminal potential, with P_T=0.

The exact compensator consequently gives

    dSbar<=(2A-eta Bbar)dt+d(local martingale),
    Sbar>=S,       Sbar_T=S_T.

All original decreasing and vertical components remain. The sublinear
growth comparison `Sbar<=(1+delta0)S+C_delta0` follows for every fixed
delta0>0. It does not assert small constants in eta or as a0 approaches
one. The uniqueness argument is sound: enough K iterations make a
power-growth fixed-point difference bounded, after which bounded
resolvent uniqueness applies.

## 5. Preserved native source floor and limitations

At one parent's physical jump, the original post-total height is its
true receiving height plus the unchanged companion height. The completed
height is at least that original total. Summing the two actual receiver
channels and using the compatible common-velocity native barrier gives

    Bbar>=Gamma j a0(1+S)^(a0-1)[S+L_native].

On the stated native gate with L_native>=1 this is exactly
`Bbar>=a0 Gamma j(1+S)^a0`. There is one scalar height tangent and no
unmatched two-colour tangent coefficient in this formula. The full
relative even row remains in the physical receiving remainder.

The result retains its conservative-law and expanded receiving-carrier
hypotheses. It does not establish a uniform 1/h rate, erase the spatial
gate complement, or pay a complete normalized copy current. These and
the actual entrance/exit/fine faces remain substantive target-closing
obligations. Within those explicit limits, the all-a finite descent and
completed source pass this audit.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
