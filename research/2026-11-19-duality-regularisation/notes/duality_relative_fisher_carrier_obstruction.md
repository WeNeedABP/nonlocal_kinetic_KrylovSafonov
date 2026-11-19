# The original and Bessel carriers cannot be interchanged in the relative-Fisher budget

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary obstruction to an all-prior absorption step;
independent audit requested. This is not a counterexample to the target
Hölder estimate or to a physical-law estimate using additional evolution.

## 1. The precise issue

The fixed-scale pair estimate in
`challenge_bessel_pair_kinetic_relative_entropy.md`, blob
`3a2f9c2341e592457f00e3a39e6ae46c079be981`, proves, for any finite prior,

    integral_0^H h^theta integral f_h
          |grad log(f_h/g_h)|^2_(B(h)) dh < infinity,
          for every theta>0,

where `f_h=S_h mu`, `g_h=Psi_m *_v f_h`, and `m` is fixed. Here `Psi_m`
has Fourier multiplier `(1+|eta|^2/(2m))^(-b)`, with `0<b<1`; in the
stable application `b=1-sigma/2`.

The finite matrix potential flux, however, has carrier `g_h`. The following
explicit prior shows that the displayed integral with carrier `g_h` can
diverge even at the seemingly natural positive weight `theta=b`. Thus a
change of carrier cannot be hidden in a weighted Cauchy--Schwarz step.

## 2. A centered point prior

Take `mu=delta_(0,0)` in `R_x^d x R_v^d`, of mass one. Use the covariance

    Q(h) = [[2h^3 I, -h^2 I], [-h^2 I, h I]],
    B(h) = Q'(h)/2 = [[3h^2 I, -h I], [-h I, I/2]].

Then `f_h` is the centered Gaussian density with covariance `Q(h)`, and
`g_h` is the law of

    Z = Z_0 + (0,W),

where `Z_0` has that Gaussian law and the independent velocity observation
noise `W` has density `Psi_m`. The Gamma--Gaussian mixture gives

    E W = 0,            E[W W^T] = (b/m) I.

All moments needed below therefore exist. No moment assumption on a
general prior is being imposed: this is one explicit prior.

For one coordinate,

    Q(h)^(-1) = [[h^(-3), h^(-2)], [h^(-2), 2h^(-1)]].

Consequently

    trace(B Q^(-1)) = 2d/h,
    e_v^T Q^(-1) B Q^(-1) e_v = h^(-2) I.              (C1)

Write `s_f=grad log f_h=-Q^(-1)z` and `s_g=grad log g_h`. Independence,
zero means, and (C1) give

    integral g_h |s_f|^2_B = 2d/h + db/(m h^2).         (C2)

Since `B` is constant in phase and `D s_f=-Q^(-1)`, integration by parts
gives the exact cross term

    integral g_h s_f^T B s_g = trace(B Q^(-1))=2d/h.    (C3)

The cutoff error vanishes: `s_f` is linear, the density `g_h` has finite
second moments, and its score has finite Fisher information. The latter
also follows directly from Gaussian-score conditional Jensen:

    I_B(g_h):=integral g_h |s_g|^2_B <= 2d/h.            (C4)

Combining (C2)--(C4),

    integral g_h |grad log(f_h/g_h)|^2_B
       = db/(m h^2) - 2d/h + I_B(g_h).                 (C5)

In particular, for `0<h<=b/(4m)`,

    integral g_h |grad log(f_h/g_h)|^2_B
       >= db/(2m h^2).                                (C6)

## 3. Exact endpoint consequence

For every `0<H<=b/(4m)`, (C6) implies

    integral_0^H h^theta integral g_h
          |grad log(f_h/g_h)|^2_B dh = infinity
          whenever theta<=1.                         (C7)

At `theta=1` the divergence is logarithmic. The upper estimate from
(C5) and (C4) is `db/(m h^2)`, so for this particular prior the integral
is finite when `theta>1`.

In contrast, the original-carrier estimate cited in Section 1 is finite
for every `theta>0`. In particular `theta=b=1-sigma/2` lies strictly
between zero and one and separates the two conclusions:

    original carrier f_h: finite weighted relative Fisher;
    matrix-flux carrier g_h: infinite weighted relative Fisher.

This also exhibits the wrong direction of the available density bound
`f_h <= C(mh)^(-b) g_h`. No reverse comparison is available here: in the
Bessel velocity tails `g_h/f_h` is arbitrarily large.

## 4. Smooth-prior version and scope

If smooth priors are desired, replace the point mass by a Gaussian of
covariance `epsilon I` on full phase. For each fixed `h>0`, the two
smoothed densities, their gradients, and the corresponding relative
Fisher integrands converge pointwise to those above as `epsilon` decreases
to zero. Fatou's lemma and (C7) show that no bound uniform over these
smooth probability priors can control the `g_h`-carrier integral at any
`theta<=1`. No singular-prior loophole repairs an all-prior claim.

This result does not prohibit an estimate that exploits the actual
physical kinetic evolution, a different entropy, or extra factors of the
ratio `r_h=f_h/g_h`. The paid power-perspective dissipation retains
`g_h r_h^q`, which vanishes relative to `g_h` where `r_h` is small. Dropping
that factor is not licensed by the pair estimates.

The next useful test is to compute every physical diffusion and transport
cross term of a proposed two-density functional and retain its exact
ratio weight. An argument can close only if the paid carrier survives,
or if a genuinely new estimate controls the missing reverse-carrier
region. The present calculation rules out the shortcut of replacing
`f_h` by `g_h` merely because the auxiliary power is positive.

## 5. The natural stable kinetic covariance

The same calculation also applies to the proposed covariance family

    Q_p(h) = [[2h^(p+2) I, -h^(p+1) I],
              [-h^(p+1) I, h^p I]],       p>=1,
    B_p(h)=Q_p'(h)/2.

Here the rescaled two-by-two matrix of `B_p` has determinant
`(p^2+2p-1)/4>0`, so the common auxiliary diffusion remains positive.
In place of (C1),

    trace(B_p Q_p^(-1)) = d(p+1)/h,
    e_v^T Q_p^(-1) B_p Q_p^(-1) e_v = p h^(-p-1) I.

Repeating (C2)--(C5) gives the exact identity

    integral g_h |grad log(f_h/g_h)|^2_(B_p)
       = dbp/(m h^(p+1)) - d(p+1)/h + I_(B_p)(g_h),
    0 <= I_(B_p)(g_h) <= d(p+1)/h.                    (C8)

Thus the `g_h`-carrier integral weighted by `h^theta` diverges at zero
for every `theta<=p`, and is finite for this prior when `theta>p`.
The original-carrier logarithmic identity still supplies every strictly
positive weight: its density comparison now uses `mh^p<=1` and yields
`D(h)<=C+bp log(1/h)+b log(1/m)`.

At the stable natural scale `p=2/sigma` and `b=1-sigma/2`, the comparison
exponent is `k=pb=p-1`. Since `k<p`, using `h^k` does not repair the
carrier replacement. The parameter `m` remains fixed throughout; no
moving-Bessel-scale identity is asserted.
