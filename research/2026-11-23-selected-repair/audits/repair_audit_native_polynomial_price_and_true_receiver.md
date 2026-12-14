# Audit ANM37: native polynomial prices and true-receiver excess

Date: 2026-11-23. Auditor: `/root/established_results`.
Verdict: **NO_GAP_FOUND in the stated finite-p price estimate and
one-sided critical-window receiver bound**.

Audited source: NPP37,
`notes/root_native_polynomial_price_and_true_receiver.md`,
Git blob `2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`.

Read the entire source. The full NPR/PBO inputs were independently
audited immediately beforehand at
`05ec776382e8ff35afef634583b3c8425895919e`. The complete VSL v2,
BRH, SMR, and GMC interfaces were read and their exact source/row
distinctions retained.

## 1. The local ball and the full output tail

The radius `a p u(z)` is legitimate even as u tends to zero:
its center stays in the fixed compact active support, its radius is
at most the PBO radius, and the chosen phase Lipschitz constant gives
`u(z')>=u(z)(1-a Lip(u)p)` on that ball. Raising to `k=2alpha/p`
loses only a fixed exponential factor, exactly as P5 states.

Expanding the Gaussian quadratic gives the P6 lower ratio with
linear error `C u|y-z|` and square error `C p u^2`, for EVERY
output y. No output compact is inserted here. Multiplication by the
actual PBO ball mass supplies the full `(p u)^Q` factor in P7.

## 2. Holder and the material exponent

In `B=K*(A/P)^(p-1)`, substituting the lower A bound changes the
Gaussian factor to K^p and the base to P^(1-p). Holder therefore
gives exactly

    int K^p P^(1-p) exp(Cu|y-z|)
       <=M^(1-p)[E_(N(0,pSigma))exp(Cu|Y|/p)]^p.

The Gaussian moment is bounded by `C exp(Cu^2/p)`; its power p
makes the bound uniform. This retains the whole Gaussian tail and
its normalization. The harmless factor exp(C p u^2) is also uniform.

The exponent calculation in P10 was independently reconstructed:

    (k-alpha)-k(1-p)-Q(1-p)
        =alpha-Q(1-p).

Thus alpha>=Q makes the remaining power of u nonnegative. The
uniform price bound is valid all the way to the zero-feature boundary;
it would not follow from this proof for an arbitrary smaller alpha.
At u=0 the prescribed source derivative is zero, while the existing
Gaussian negative-power integrability ensures B itself is meaningful.

## 3. Exact receiver relation and its weighted integration

The identity

    (pi(z+h)/pi(z))^(1/(m-1))
       =(v(z+h)/v(z))[B(z+h)/B(z)]^(1/(m-1))

is exactly P12. It uses the same old backprojection at the actual
receiver. For pi(z)>=p^L, the polynomial receiver-price upper bound
gives the factor `1+O_L(p(1+log(1/p)))`; constants may depend on
the fixed field stage and its PBO/Gaussian band. At a zero receiver
the desired positive part vanishes automatically.

For pi(z)<p^L, the identity `C theta=pi(z)v(z+h)/2` and the TRUE
upper cap v(z+h)<=1 yield P14. This is why no ratio or a uniform
positive lower material price is required on that set.

BRH's negative-power mean bound gives
`int C T^(1/r)<=I_h<=M`, while `int C<=M` and r is in (0,1).
Holder proves `int C T<=M` under the original Euler source mass.
Consequently P16 is valid uniformly for every physical increment.
There is no substitution of an unweighted source/noise moment.

## 4. Critical integration and parameter order

The stable mass outside radius `eta/(sqrt(p)kappa)` is exactly a
fixed multiple of `p^(sigma/2)kappa^sigma eta^(-sigma)`.
Multiplying P16 by a fixed bounded ORIGINAL row coefficient thus
gives P18. A possibly unbounded source multiplier cannot be inserted
in place of that coefficient without another estimate; the source
does not claim otherwise.

The per-mark constant bound is used only on the critical window.
GMC supplies the quadratic factor at singular small marks. The
price bound itself includes arbitrary receiving marks, including
receivers on the fixed zero-feature exterior.

The order alpha, H, classical field stage, then p is justified by
NPR's exact two-atom entrance comparison, with the later actual-law
annuli/lag/error choices still allowed to depend on p. A fixed
positive elapsed-time band is indispensable for the PBO input and
is explicitly retained. The initial calendar boundary layer is not
resolved by this estimate.

Conclusion: NPP proves a genuine polynomial replacement for the
previous exponential source-price bound, and pays only the positive
part where a true receiver exceeds its relaxed optimum. It does not
pay the opposite receiver deficit or SMR's signed critical row mean.
The unrestricted target remains open.
