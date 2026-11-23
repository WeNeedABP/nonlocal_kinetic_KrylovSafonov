# The hard determinant can retain the actual immutable entrance label

Date: 23 November 2026. Author: `/root/established_results`.
Identifier: **ITC37**.
Status: **self-reviewed actual-history transfer and current estimate;
independent audit requested**. The resulting tag current is not yet
controlled. No passive-current refitting or target conclusion is made.

## 1. Exact inputs and the actual tagged law

Use the complete PGR37 source
`potential_posterior_pair_identity_and_gray_remainder.md`, frozen blob
`5b6f177a6aacbc25d9f28339603cce2fc4207b2b`, especially P3--P6 and
P11--P21. The complete source was read. It is independently reviewed
elsewhere in this window; this note does not audit its antecedents.

The exact inherited actual-law inputs, read with their matching audits,
are DCC35 `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, audit
`971f57c4998fad5e06cdca9f182b39d5b36fb543`; PGC35
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`, audit
`80b91d9b118cb35215c0cd1029a93376a3f517d7`; SLO35
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, audit
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`; RTO35
`b892602da21bb595d11a16dc13a3cc885e57455c`, audit
`caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`; and CFC35
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, audit
`bab3fdbc01cd2fff6aec1afaa0cbe7361d289b5b`.

Start the one actual common Markov law from its native two-anchor
mixture. Retain the immutable entrance label `I in {0,1}` as an
additional coordinate; it never changes. Conditional on I=i, the own
cap is f_i. The actual phase row q_* is the same common row for both
labels. This augmentation neither conditions nor alters the physical
history. Denote its current joint prior by `mu_tilde(dz,dI)` and its
phase marginal by mu.

Write

    d_own,0=E f_I(0,Z_0),
    M_own(t)=d_own,0+int_0^t[C(u)+eta]du.                  (I1)

The native own-anchor construction makes d_own,0 bounded and tending
to zero in its permitted classical-stage limit. We do not apply an
individual-height estimate to the opposite entrance label.

## 2. The active label disagrees with the entrance label only on paid mass

Let `chi(z)=1` when cap zero is active and `chi(z)=0` when cap one
is active, choosing either value at a both-inactive phase. Let
`I_0=1_(I=0)`. The exact maximum-cap property implies

    chi(Z_t) != I_0  ==>  f_I(t,Z_t)=H.                    (I2)

This remains true at real jump receivers and at the common plateau.
No continuity of the active label along a path is asserted.

The actual common source inequality for each cap, conditional on its
own initial label and then averaged, gives full-tail Dynkin

    E f_I(t,Z_t)+delta E int_0^t J_I(u,Z_u)du
                                               <= M_own(t). (I3)

Thus the current mismatch mass obeys

    epsilon_tag(t):=E|chi(Z_t)-I_0|
                          <=M_own(t)/H.                   (I4)

This is an individual OWN-cap estimate, not PGC's pooled-D estimate.
PGC alone cannot identify a label switch, since a jump can change
the active color while both endpoint minima D remain small. I2--I3
retain the true own-cap receiver H at such a jump, which pays it.

The stronger maximal mismatch probability is bounded by the same
fixed-horizon own-height budget divided by H, by the first crossing
argument with levels increasing to H. Only the one-time bound I4
is used below.

## 3. Lift PGR's exact posterior without changing the observation

Fix a positive covariance Gamma, with Gaussian K and physical jump
map L. Let

    p=K*mu,
    pi_y(dz,dI)=K(y-z)mu_tilde(dz,dI)/p(y),
    m_i(y)=E_(pi_y)g_i(z),
    theta(y)=(1/2)log[m_1(y)/m_0(y)],
    g_i=exp(-Bf_i/H), ell=exp(-B),
    kappa=||Gamma^(-1/2)L||.                              (I5)

These are exactly the original physical observation and old decision;
the Gaussian simply ignores the immutable tag. In particular
`ell<=m_i<=1` and `|theta|<=B/2` remain unchanged.

For any fixed source coefficient `0<=r(z,w)<=Q`, even in w, PGR's
hard determinant coefficient is

    b_hard(y,w)=p(y)(1-ell^2)
                        Cov_(pi_y)(r_w,chi)/sqrt(m_0m_1).  (I6)

The coefficient can be the actual selected excess q_*-a, or a declared
sourcewise comparator such as LCR37's r_low. In the latter case only
the coefficient changes; the prior and its tagged history in I1--I5
remain those of q_*. No Dynkin formula for the comparator is used.

Define the genuine entrance-tag coefficient

    b_tag(y,w)=p(y)(1-ell^2)
                         Cov_(pi_y)(r_w,I_0)/sqrt(m_0m_1). (I7)

It still has the ACTUAL soft denominator and ACTUAL theta. It has not
been replaced by the Euler coefficient of a separately fitted tag
entropy.

## 4. Exact coefficient error and the full stable current estimate

Set `e(z,I)=chi(z)-I_0`, `|e|<=1`, and

    rho_tag(y)=E_(pi_y)|e|,
    int p rho_tag = epsilon_tag.                         (I8)

The elementary independent-posterior-pair covariance formula gives

    Cov_pi(r,e)
       =(1/2)E_(pi tensor pi)[(r-r')(e-e')].

Because `|r-r'|<=Q` and `|e-e'|<=|e|+|e'|`,

    |b_hard-b_tag|
       <= Q(1-ell^2)/ell * p rho_tag.                    (I9)

The posterior noise estimates P11--P16 apply without alteration on
the augmented source: the Gaussian noise remains independent of
(Z,I), and its marginal is still standard Gaussian after whitening.
They allow any bounded output deficit rho of prescribed p-mass; no
independence between rho_tag and that noise is needed.

For the complete paired stable current

    T_hard=int nu(dw)/2 int b_hard(y,w)delta_(Lw)^2theta(y)dy,
    T_tag =int nu(dw)/2 int b_tag(y,w) delta_(Lw)^2theta(y)dy,

I9 and PGR P16 prove

    |T_hard-T_tag|
       <=C_(B,d,sigma) Q kappa^sigma
               epsilon_tag[1+log(1/epsilon_tag)].          (I10)

Use the zero convention at epsilon_tag=0. Every small and large
stable mark is included. The signed tag coefficient itself has a
well-defined full pairing at each positive covariance by PGR's
same argument with rho=1.

## 5. Actual RTO averaging and the combined remainder

The actual prior and tag mismatch are independent of the realized
future covariance. CFC therefore averages I10 directly:

    E_Gamma |T_hard-T_tag|
       <= C Q/(T-t) epsilon_tag(t)
                            [1+log(1/epsilon_tag(t))].     (I11)

The common future height buffer multiplies both features by s(t),
leaves theta unchanged, and multiplies all coefficients and currents
above by exactly s(t)<=1. A fixed-terminal positive-part multiplier
also lies outside the covariance expectation. These operations
preserve I10--I11.

Together with PGR's original gray determinant remainder, the FULL
linear decision term has the decomposition

    T_r = T_tag + E_remainder,

    E_Gamma |E_remainder|
      <= C Q/(T-t) [omega(epsilon_gray)+omega(epsilon_tag)],
    omega(x)=x[1+log(1/x)], omega(0)=0,
    epsilon_gray=int[1-exp(-BD/H)]dmu.                    (I12)

PGC gives `epsilon_gray<=B M_gray(t)/H`, while I4 gives
`epsilon_tag<=M_own(t)/H`. At bounded native unscaled budgets,
both terms in I12 are bounded by

    C log(H)/[H(T-t)],                                   (I13)

with constants independent of the gray penalty R. For small or
variable entrance/source budgets, the literal expression I12 should
be retained; no positive birth lower bound is required.

## 6. What the transfer does and does not establish

The remaining opposite-label covariance in I7 now uses the genuine
immutable entrance colors of ONE actual physical history. Those two
tagged populations are passive under the same q_*; that fact can be
used in a subsequent dynamic argument.

It does not follow that T_tag is their standard passive entropy
current. The decision theta and denominator sqrt(m_0m_1) in I7 are
still the original cap-feature quantities. Refitting them changes
receiving tests on all physical marks, including incoming tails, and
requires a separate estimate. I10 supplies no such estimate.

Likewise the pair in I9 is independent only CONDITIONAL ON the
Gaussian output. Its integrated coupling is not the independent
pair of actual kinetic histories. PGR's rare-prior domination
obstruction remains applicable. Retaining genuine entrance labels
does not create a new admissible Markov evolution for repeatedly
posterior-resampled pairs.

This transfer removes the declared active-label mismatch at a proved
R-independent height scale. Controlling the remaining tag current
with the same-prior decision/source reserves or a genuine native
occupation potential remains the open bridge.
