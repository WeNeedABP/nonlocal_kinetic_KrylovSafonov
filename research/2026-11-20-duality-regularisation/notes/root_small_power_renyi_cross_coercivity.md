# Small-power Renyi action controls a cross affinity with an inverse-overlap gain

Date: 20 November 2026. Author: `/root`.
Identifier: **SRC34**. Status: exact positive-channel inequality. Independently
reconstructed by `/root/native_challenge` during its derivation. It is a
velocity-channel statement, not a kinetic communication theorem.

The input action is ULR34,
`challenge_unrevealed_large_clock_renyi_action.md`, exact Git blob
`36798783f02a22e0aa7a5b01676a3ffd028d6bb5`, ULR11--14. Its derivation
allows every `p>0`; the former condition `p>2` belongs to an absolute
history-summability certificate, not to that finite source identity.

## S1. Exact common-channel definitions

Let `a_0,a_1` be positive integrable output densities, put

    e(y)=sqrt(a_0(y)a_1(y)),    E=int e>0,
    T_0(y)=(1/2)sqrt(a_1(y)/a_0(y)),
    eta=1/(p+1).

Let G be a symmetric probability measure on velocity increments and D
the fixed physical velocity direction in the declared observer. Define

    Delta(y,w)=log T_0(y+Dw)-log T_0(y),
    N_G=(1/eta)int dy int G(dw) e(y)[cosh(eta Delta)-1],
    J_G=int dy int G(dw) sqrt(a_0(y)a_1(y+Dw)).             (S1)

Here `J_G=<sqrt(a_0),G*_D sqrt(a_1)>` is a cross affinity of square-root
densities. It is NOT the Hellinger overlap after convolving both full
densities by G. Its mass is finite, bounded by `sqrt(M_0M_1)` by the
L2 contraction of the probability convolution. Allow `N_G=+infinity`;
the assertions then have their evident extended-value meaning.

For `0<p<=1`, equivalently `eta>=1/2`,

    J_G <= E^(1-1/(2eta)) (E+eta N_G)^(1/(2eta)).          (S2)

For `0<p<1` this becomes the coercive lower bound

    N_G >=(p+1)[J_G^(2/(p+1))/E^((1-p)/(p+1))-E].        (S3)

The right side may be negative; the original `N_G>=0` is always
retained. At `p=1`, S3 reads `N_G>=2(J_G-E)`. No inverse-overlap
conclusion is asserted for `p>1`.

## S2. Proof using the exact symmetric pair measure

The measure

    dPi=(e(y)+e(y+Dw))/(2E) dy G(dw)

is a probability measure. The change `(y,w)->(y+Dw,-w)` preserves it
and changes Delta to -Delta. Consequently

    E_Pi exp(eta Delta)=E_Pi cosh(eta Delta)
                       =1+eta N_G/E.                    (S4)

Pointwise,

    sqrt(a_0(y)a_1(y+Dw))
         =sqrt(e(y)e(y+Dw)) exp(Delta/2)
         <=(e(y)+e(y+Dw))/2 exp(Delta/2).

Thus `J_G<=E E_Pi exp(Delta/2)`. Since `1/(2eta)<=1`, concavity of
the corresponding power, applied to `exp(eta Delta)`, gives

    E_Pi exp(Delta/2)
       <=[E_Pi exp(eta Delta)]^(1/(2eta)).

Together with S4 this proves S2, and rearranging proves S3. The proof
uses the ORIGINAL symmetric common channel throughout. It makes no
claim about an arbitrary pair of output-conditional coefficient rows.
Positive density approximations and monotone/truncation arguments can
handle zeros where a separate application needs them; no undefined
zero log odds are substituted directly into S1.

## S3. A weighted integral form with the same source carrier

Let the densities and G vary over any declared nonnegative carrier
measure dm, retaining S1 on each fibre and `0<p<1` fixed. Holder's
inequality with exponents `2/(1-p)` and `2/(1+p)` yields

    int J_G dm
      <=(int E dm)^((1-p)/2)
           [int(E+N_G/(p+1))dm]^((1+p)/2).             (S5)

Therefore, if the second integral is uniformly finite and the first
overlap integral tends to zero, then this cross affinity tends to zero
with the explicit power `(1-p)/2`. The carrier dm can include the
original large-mark rate, physical time, a physical weight and observer
age. It must be the SAME carrier on the action and on the claimed
affinity; no independent source budget may be substituted in S5.

In ULR34, the action appears with structural coefficient c_* and the
finite relative loss `c_res E`. Those constants remain in any use of
S3 or S5. The Gaussian large-branch scalar curvature has already been
spent to produce N_G; S5 does not create a second copy of that source.

## S4. Why the small-power range is worth investigating

A simple two-state symmetric channel displays the exponent. Take the
two density pairs `(1,epsilon)` and `(epsilon,1)`, and let the channel
swap the states. Then `E=2sqrt(epsilon)`, `J_G=1+epsilon`, and

    N_G=(2sqrt(epsilon)/eta)
                            [cosh(eta log(1/epsilon))-1].

For `eta>1/2`, this diverges at order
`epsilon^(1/2-eta)`. It is a statement about this common-channel
functional, not an example satisfying the kinetic target. It shows
why the range `p<1` should not be dismissed merely because an earlier
absolute operational-history bound required `p>2`.

At finite classical cap and positive fine lag the ULR source identity
is valid for this small p. A native use would have to pay the potentially
divergent fine history by the retained action/source before taking the
fine limit. The old standalone summability argument is unavailable.

## S5. The important concentration and transport limitations

Data processing does NOT identify J_G with
`int sqrt((G*_D a_0)(G*_D a_1))`. For the Gaussian channel used by ULR,
write G=P_t and use its semigroup square root: Jensen gives
`P_(t/2)sqrt(a_i)<=sqrt(P_(t/2)a_i)`, so their integrated product J_G
is at most the Hellinger overlap at half time and therefore also at
time t. This domination is NOT asserted for an arbitrary symmetric
probability kernel (the two-state swap would disprove it). Thus an
upper bound on J_G does not give an upper bound on the fully Gaussian-
smoothed overlap. Concentrated
velocity peaks can make the L1 norm of their square roots small and
therefore make J_G small even while their smoothed density overlap is
positive. Any native lower bound for J_G must price this concentration.

Moreover D is still a velocity direction in the inverse-sheared current
coordinates. If the colours differ only in position, the velocity action
alone does not force communication. A complete use must connect the
original kinetic transport, source-paid posterior regularisation and
the declared observer family. S2--5 are an exact input to that task,
not a resolution of its spatial or mixed-carrier obligations.
