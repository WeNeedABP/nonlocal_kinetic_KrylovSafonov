# A global affine cap contrast with small actual action and full product energy

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **ACP37**.
Status: **self-reviewed phase-field interface and physical product bounds;
independent audit requested**. The covariance-copy and complete entropy
correction are not supplied by this note.

## 1. Exact scope and frozen inputs

Use the actual common SLO/RTO source-feasible law, its complementary
classical caps and full stable receiving values. Write

    A_q=Y+L_q, Y=partial_t+v.grad_x,
    L_q f=int q delta_w^2 f nu(dw)/2,
    Gamma_q(f,g)=int Delta_w f Delta_w g q nu(dw),
    Gamma_q(f)=Gamma_q(f,f),
    J_f=int |delta_w^2 f| nu(dw)/2.

The actual row satisfies `a<=q<=b`, is even in w, and has its
state-dependent excess confined to the declared finite annulus. The
constant background retains ALL small and large stable marks.

Assume

    0<=f_i<=H, max(f_0,f_1)=H,
    A_q f_i+delta J_i<=C(t)+eta.

Set `D=min(f_0,f_1)`, `d_0=E D(0,Z_0)`, and let

    M=d_0+int_0^T[C(t)+eta]dt.                              (A1)

Constants below may depend on the fixed horizon, structural tuple,
delta and the fixed B>0, but never on H, R, the controlled annulus
or the classical stage. The source C is nonnegative. The law has
probability mass one.

The complete sources and relevant version-specific audits were read:

* PGC35 `d51f6af0382a6a33828fdc439d07c9addbe04fd8`, audit
  `80b91d9b118cb35215c0cd1029a93376a3f517d7`;
* RTO35 `b892602da21bb595d11a16dc13a3cc885e57455c`, audit
  `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`;
* SLO35 `4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, audit
  `21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`;
* PGR37 `5b6f177a6aacbc25d9f28339603cce2fc4207b2b`, matched audit
  `audits/challenge_audit_posterior_pair_gray_remainder.md` in this window;
* ITC37 `edcb8fe9ae6e8046412011ca539e0d9f3857ef35` for the distinction
  between immutable labels and actual classical phase fields.

## 2. A classical phase field close to the active color

Define the affine cap contrast

    xi(t,z)=[H+f_1(t,z)-f_0(t,z)]/(2H).                    (A2)

Then `0<=xi<=1`. Let chi be the color-zero active indicator used by
PGR, choosing either value at a both-inactive point. Complementarity
gives the EXACT pointwise formula

    |xi-chi|=D/(2H).                                      (A3)

Indeed on color zero, xi=1-D/(2H); on color one, xi=D/(2H);
on the common plateau xi=1/2 and D=H. Thus no spatial regularity
of chi is needed. The field xi itself has the full classical
regularity of the caps, including their exterior constant plateau.

Unlike a passive entrance bit, xi has its actual phase material and
jump sources. Their identities are exactly

    A_q xi=[A_q f_1-A_q f_0]/(2H),
    Y xi=[Yf_1-Yf_0]/(2H),
    delta_w^2 xi=[delta_w^2 f_1-delta_w^2 f_0]/(2H).         (A4)

PGC's pooled actual-law ledgers consequently imply, for every
bounded actual stop theta<=T,

    E int_0^theta [|A_q xi|+|Yxi|+J_xi]dt
                                      <= C M/H.           (A5)

This is a FULL actual material/source statement. The weighted
population xi mu is not declared passive; its reaction A_q xi
is retained and paid by A5.

## 3. Full actual squared-jump energy is also O(H^{-1})

Put `beta=B/H` and `g_i=exp(-beta f_i)`. Since both source and
receiver heights lie in [0,H], the mean value theorem gives

    |Delta_w f_i| <= exp(B) beta^(-1)|Delta_w g_i|.

Using A2,

    |Delta_w xi|^2
      <= (2H^2)^(-1)sum_i|Delta_w f_i|^2
      <= exp(2B)/(2B^2)sum_i|Delta_w g_i|^2.               (A6)

PGC's full exponential-source energy, on the SAME actual law,
therefore yields

    E int_0^theta Gamma_q(xi)dt <= C_B M/H.                (A7)

No bound of a squared first increment by a paired second increment
was used. Such a pointwise shortcut would be false even for a
bounded function odd around its source. The convex exponential
ledger is what proves A7.

If a comparator coefficient `0<=r<=Q` is used instead, every
nonnegative receiving integrand is dominated by `(Q/a)q`. Hence
A7 also controls its full r-energy on the actual q prior. This
does not make r the generator of that prior.

## 4. Replace the hard determinant, keeping its actual decision

Use PGR's exact Gaussian posterior at one positive covariance:

    p=K*mu, pi_y(dz)=K(y-z)mu(dz)/p(y),
    m_i=E_(pi_y)g_i, theta=(1/2)log(m_1/m_0),
    kappa=||Gamma^(-1/2)L_t||.

For any even `0<=r(z,w)<=Q`, define

    b_xi(y,w)=p(y)(1-ell^2)
                     Cov_(pi_y)(r_w,xi)/sqrt(m_0m_1),
    ell=exp(-B).

PGR's hard coefficient b_hard uses chi in place of xi. The
posterior-pair covariance identity and A3 imply

    |b_hard-b_xi| <=C_B Q p rho_xi,
    rho_xi=E_(pi_y)[D/(2H)],
    int p rho_xi=epsilon_xi=E D/(2H).                     (A8)

The original cap features, denominator m_i and old theta have
NOT been refitted. PGR's shifted posterior-moment estimate gives
the full stable paired-current bound

    |T_hard-T_xi|
      <=C_B Q kappa^sigma omega(epsilon_xi),
    omega(u)=u[1+log(1/u)], omega(0)=0.                   (A9)

As in PGR/ITC, the common future buffer multiplies these currents
by its same scalar s(t)<=1. The actual RTO average satisfies

    E_Gamma|T_hard-T_xi|
          <=C_B Q (T-t)^(-1)omega(E D/(2H)).              (A10)

Combining A10 with PGR's original gray determinant error gives

    T_r=T_xi+E_rem,
    E_Gamma|E_rem|
      <=C_B Q (T-t)^(-1)
           [omega(int(1-exp(-BD/H))dmu)+omega(E D/(2H))]. (A11)

On the native bounded unscaled budget this is
`C log(H)/(H(T-t))`, independent of R. The remaining coefficient
now contains a globally classical PHASE field with A5--A7, rather
than a merely measurable active label. It is not automatically a
standard passive entropy coefficient.

## 5. Exact physical product and an unweighted corrector bound

For another admissible bounded classical phase test P, the complete
nonlocal product identity is

    A_q(xi P)=xi A_q P+P A_q xi+Gamma_q(xi,P).             (A12)

Every original receiving increment occurs in the last term. For
`|P|<=K` and finite actual energy
`E_P=E int_0^theta Gamma_q(P)dt`, A5, A7 and Cauchy--Schwarz give

    |E int_0^theta P A_q xi dt|
      +|E int_0^theta Gamma_q(xi,P)dt|
        <=C K M/H + C sqrt(M/H) sqrt(E_P).               (A13)

The same statement holds for bounded semimartingale correctors
when A12 is read through the full quadratic-covariation product
formula and their actual martingale energy replaces E_P. This
requires that energy as a premise; boundedness alone does not
bound arbitrary martingale energy.

For an honest nonnegative future potential `0<=P<=K` with
`dP=dM_P-a_tdt` and terminal value zero, the conditional future
clock bound implies `E int a_tdt<=K`. Its square identity gives
`E[M_P]_theta<=C K^2`, after the usual honest stopping. Thus A13
is `O(K/H+K/sqrt(H))` at bounded M in that declared setting.
This is a physical product estimate, not an observer-copy estimate.

## 6. A conditional estimate for the literal weighted-kernel cross term

The next useful sufficient regularity condition is stated explicitly;
it is NOT asserted for an unconstructed correction.

At a fixed time and realized covariance, write

    K_y(z)=K_Gamma(y-z), Phi_y(z)=K_y(z)P_y(z).

Suppose a candidate translated corrector has uniform bounds

    |P_y(z)|<=K_N(t),
    |P_y(z+L_t w)-P_y(z)|
                  <=L_N(t)min(kappa|w|,1)                  (A14)

for every source z, output y and physical mark w. K_N,L_N may
depend on the independent observer realization. This is a bound
on the TRUE simultaneous source/receiver corrector, not on its
value at a frozen source.

The exact product increment is

    Delta_w Phi_y=K_y(z+L_t w)Delta_w P_y
                                  +P_y(z)Delta_w K_y.     (A15)

A Gaussian translation has
`int |Delta_w K_y|dy<=C min(kappa|w|,1)`. Since each K_y integrates
to one, A14--A15 imply

    int |Delta_w Phi_y|dy
             <=C[K_N(t)+L_N(t)]min(kappa|w|,1).            (A16)

This keeps both terms of the weighted product; it does not replace
`P(K*G)` by `(PK)*G`.

Let psi_t(y) be any bounded output multiplier, `|psi|<=C_psi`.
For an age floor epsilon>0, actual source/mark Cauchy--Schwarz and
the full radial stable integral give

    |E_(N,physical) int_0^(T-epsilon) int dy psi_t(y)
                                  Gamma_q(xi,Phi_y)dt|
      <= C C_psi sqrt(M/H)
          [int_0^(T-epsilon)
                 E_N((K_N+L_N)^2 kappa^sigma)dt]^(1/2).   (A17)

To verify A17, first use A16 in the absolute full mark pairing.
The first Cauchy factor is exactly the actual energy A7; it has
no observer weight because the actual physical law is independent
of the realized clock. The other factor is bounded by q<=b and

    int min(kappa^2|w|^2,1)nu(dw)=C kappa^sigma.

If an independent construction proves

    E_N[(K_N+L_N)^2 kappa^sigma]<=C/(T-t),                 (A18)

then A17 becomes

    C C_psi sqrt((M/H)log(T/epsilon)).                    (A19)

On a polynomial GRC age floor this is `O(sqrt(log H/H))`.
Any explicitly retained fixed inverse-age power in place of A18
can likewise be inserted into A17; it must not be hidden in its
constant.

The source part of the same product costs only

    E|int_0^(T-epsilon) int dy psi_t(y)Phi_y A_q xi dt|
        <=C C_psi (M/H) sup_t E_N K_N(t),                 (A20)

when the displayed supremum is finite, because
`int|K_y P_y|dy<=K_N`. No posterior-weighted action has been
inferred from an unweighted estimate: the exact kernel mass one
and the declared uniform corrector bounds prove A17/A20.

## 7. What remains before this can close a proof

A2--A11 are actual field/current identities and estimates. A12--A13
are exact physical product bounds. A17--A20 are sufficient estimates
under the expressly additional corrector regularity A14 and its
moment bound. They do not establish those bounds for a proposed
potential, and they do not calculate its covariance-removal current.

A complete correction still needs its full first variation, its
old-decision Euler terms, the exact covariance jump/copy contribution,
the signed cap baseline, and its coarse/fine values on the same law.
Those pieces cannot be omitted because the physical cross term is
now small. The all-tail mismatch between multiplying a Gaussian
convolution and convolving a weighted kernel remains a separate
operator identity to be proved.

The purpose of the interface is precise: replacing the hard label
by a global actual phase field gives an R-independent small source
and energy resource. A legitimate complete correction can use an
H^{-1/2} cross error; it does not have to manufacture an H^{-1}
pointwise bound. No completed propagation inequality or new target
result is asserted here.
