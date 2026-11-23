# A full-stable physical contact error below order one

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PCT37**.
Status: proved auxiliary physical-generator estimate for `0<sigma<1`.
It is not a complete current or regularity theorem.

## 1. Exact hypotheses and result

Use NBO37,
`potential_bounded_negative_power_obstacle_and_price_contact.md`,
exact Git blob `4dbc1d752be9b8ad392dd9168024601c231a18cd`, and its NPP37
input `2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, independently audited
at `b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`.
Keep the same actual native law and fixed classical fields, full physical
receivers and positive elapsed-time/observer-age bands. Choose
`alpha>=max(3,Q)` before the native field stage, and let

    v=u^alpha, w=B^(-p/(2-p)), h=a_p w-v>=0,
    pi=2v^(2/p-1)B.                                    (T1)

NBO gives `0<=h<=2` for sufficiently small p and

    int pi h dmu <= C M p[1+log(1/p)],
    int_(u>0) pi u^(-s)dmu <=2M, 0<=s<=alpha,
    D^2 log w <= Sigma^(-1)/(2-p).                      (T2)

The native u has a fixed global phase Lipschitz bound and a fixed bounded
velocity Hessian. Those are available at the declared classical cap
stage. No second spatial derivative is assumed. In terminal free
coordinates the physical direction is the same bounded linear map L;
all derivative statements below are restricted to that physical
velocity direction when a second derivative is used.

Let the actual even row q(z,w_mark) be bounded above by b_0. For every
fixed `0<sigma<1`,

    int pi(z) [L_q h(z)]_- dmu(z)
      <=int pi(z) int [h(z)-h(z+L w_mark)]_+
                                      q(z,w_mark)nu_sigma(dw_mark)dmu(z)
      <=C_(stage,sigma) M
                         {p[1+log(1/p)]}^(1-sigma/2).   (T3)

The constants are uniform in p, the actual admissible row and its finite
control annuli on the fixed bands. They may depend on the chosen native
classical stage, alpha, the covariance-band bounds and the structural
tuple. Every small and large physical mark is included. No low-feature
set is discarded in T3.

## 2. Local upper curvature of the nonnegative obstacle gap

At an active source set `u_0=u(z)>0`. The fixed phase Lipschitz bound
gives a phase ball of radius `r=c_stage u_0` on which `u>=u_0/2`.
Choose c_stage small enough also to keep r<=1. The global obstacle
`v<=a_p w`, the upper bound `w<=1`, and `a_p<=2` imply on that ball

    -C_alpha[1+|log u_0|] <= log w <=0.                 (T4)

The semiconcavity in T2 and the elementary secant estimate on a smaller
concentric ball yield

    |grad log w| <= C_stage(1+|log u_0|)/u_0.            (T5)

For example, apply the quadratic upper support estimate of log w at
opposite endpoints of a segment contained in the ball, and use its
lower bound T4 at those endpoints. This bounds both directional
derivatives and uses no lower Hessian bound on log w.

Since `D^2 w=w[D^2 log w+grad log w tensor grad log w]`, T2 and T5 give
an upper Hessian bound for w. The fixed velocity Hessian of v now gives,
on a smaller physical velocity ball,

    D_(physical)^2 h <= K(u_0) I,
    K(u_0)=C_stage u_0^(-2)[1+|log u_0|]^2.              (T6)

Enlarge C_stage so K also dominates a fixed multiple of r^(-2).
Only an UPPER Hessian is asserted. A narrow concave corner is not
excluded by T6.

## 3. A nonnegative semiconcave function has a small downward jump cost

Let a=h(z). On the local velocity ball h is nonnegative, at most two,
and has upper Hessian K=K(u_0). At interior points, testing the quadratic
upper support in the direction opposite the gradient at distance
`sqrt(2h/K)` gives

    |grad_(physical) h|^2 <=2K h.                       (T7)

The chosen enlargement of K ensures that this test stays in the ball;
the same estimate holds on a smaller ball around z. At h=0 it follows
by continuity. Therefore sqrt(h) is locally Lipschitz with constant
`sqrt(K/2)`, including across its zero set. Along a physical segment,

    h(z+L w_mark) >= [sqrt(a)-sqrt(K/2)|w_mark|]_+^2.

Combining this with global nonnegativity, and enlarging K once more
to cover marks outside the local ball, proves the GLOBAL receiving
inequality

    [h(z)-h(z+L w_mark)]_+
                         <=min(a,C sqrt(K a)|w_mark|).  (T8)

The right side bounds large jumps by the true sending gap a; no receiver
has been moved to a plateau or cemetery. For `0<sigma<1`, its complete
stable integral is finite and obeys

    int min(a,C sqrt(K a)|w_mark|)nu_sigma(dw_mark)
                      <=C_(d,sigma) K^(sigma/2)
                                            a^(1-sigma/2). (T9)

This follows by splitting the radial integral at `sqrt(a/K)`.
Its two factors are `1/(1-sigma)` and `1/sigma`; in particular the
estimate is not uniform as sigma approaches one.

## 4. The exact price moments absorb the zero-feature boundary

Put beta=sigma/2 and gamma=1-beta. By T6 and T9, the weighted cost is
at most

    C int pi h^gamma u^(-sigma)[1+|log u|]^sigma dmu.

Holder with exponents 1/gamma and 1/beta gives

    <=C [int pi h dmu]^gamma
              [int_(u>0) pi u^(-2)(1+|log u|)^2 dmu]^beta. (T10)

Since alpha>2, choose a fixed s with `2<s<alpha`. Then
`u^(-2)(1+|log u|)^2<=C_s u^(-s)` on `0<u<=1`.
The exact T2 price moment bounds the second factor by `(C_s M)^beta`,
and the first line of T2 bounds the first factor. This proves T3.

Thus the potentially poor local geometry as u tends to zero is paid
by an exact moment of the ACTUAL material price. There is no uniform
unweighted derivative assertion near the cap boundary and no omitted
low-feature remainder.

## 5. Sign and scope

For sigma<1 the oriented full-stable generator is absolutely convergent
at each fixed classical source; evenness also identifies it with the
paired generator. The first inequality in T3 is simply that the negative
part of an integral is bounded by its integrated negative part.

The estimate controls the NEGATIVE physical generator of the nonnegative
gap `h=a_p w-v`. It implies the corresponding weighted lower comparison
between `a_p L_q w` and `L_q v`, with the error in T3. It does not give
an upper comparison of those generators. It also does not control
`Yh`, differentiate the small contact integral, or identify a corrected
covariance-copy/Euler cancellation. Those are separate obligations in a
complete source-current transfer.

For sigma>=1, an upper Hessian and a nonnegative gap alone do not
justify T9: the linear small-mark bound is not integrable. No extension
to that range or resulting unrestricted regularity sector is asserted.
