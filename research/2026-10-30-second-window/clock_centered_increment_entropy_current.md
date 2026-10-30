# The centered increment current: exact sign, full-fraction bound, entropy cost

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary derivation; independent audit requested.
The matched physical-lag sum and its terminal spatial trace remain open.

This treats the incoming-history term for SDK's zero-remainder bridge
through its centered CURRENT INCREMENT. It proves an entropy replacement
for the crude 1/h cap in that current's Gaussian-observed energy. The
relative entropy of the actual incoming history is retained throughout.

## ICE1. Conditional actual histories and the observed increment current

Fix one common-clock mark q, its permitted conditioning data, and a
probability mixture pi of actual incoming histories j. Let its incoming
phase point be z_j=(x_j,v_j). At fraction u in (0,1], SDK's marginal
increment law is

    Y_(j,u) ~ f_j(y/sqrt(Q_j u)) g_(Q_j u)(y)dy,
    a<=f_j<=b,      f_j even,      c_0 q<=Q_j<=C_0 q.        (ICE1)

Each displayed density is normalized. Let A_j>0 and B_j>=0 be incoming
history weights, constant through this bridge. For the application,
A=2-W_pre and B=Z_h(pre), so B<=A/h. They are not replaced by constants
or by arbitrary fresh priors at different physical times.

Observe `z_j+L_0 Y_(j,u)+G_(S(u))`, with `L_0=(0,I)^T` and one positive
Gaussian covariance S(u) common to the conditioned histories. Denote
the two observed densities by m,n and their increment currents by

    D_m=integral A_j [Y_(j,u) P_(j,u)]*G_(S(u)) dpi(j),
    D_n=integral B_j [Y_(j,u) P_(j,u)]*G_(S(u)) dpi(j),
    r=n/m,       K=D_n-r D_m.                              (ICE2)

The vector Y in these currents is the actual current increment. It
does not include the independent observation noise. This definition
avoids estimating the large uncentered incoming velocity separately.
Write M=mass(m), N=mass(n); these masses do not depend on u. If N=0,
all subsequent recent-population quantities are zero.

Assume explicitly `0<M<infinity` and `0<=N<infinity`; these hold for
the actual old/recent weights. The bounded-ratio application also makes
the history entropy below finite. If that entropy is infinite, its
upper bounds are interpreted in the extended nonnegative sense.

Define the canonical observed entropy and incoming-history entropy

    H(u)=integral n log(n/m)-N log(N/M),
    H_hist=integral B_j log(B_j/A_j)dpi(j)-N log(N/M).       (ICE3)

They are nonnegative and `H(u)<=H_hist` by conditional Jensen for the
common observation channel. A bounded ratio B/A makes them finite.

## ICE2. A sub-Gaussian bound for the posterior increment mean

First freeze j. Put `a_*=Q_j u` and
`ell=||L_0^T S^(-1)L_0||`. The full phase observation has a sufficient
statistic `T=Y+N_B`, where `B=(L_0^T S^(-1)L_0)^(-1)`, as in BCG3.
Set `F(T)=E[Y|T]`. There are structural constants C,C_d such that

    E exp(|F(T)|^2/[C a_* min(1,a_* ell)]) <= C_d.          (ICE4)

Here is a proof retaining the dependence on small a_* ell. The density
of T lies between a and b times `g_(a_* I+B)`. Conditional on T=t,
the law of Y is a bounded tilt of the Gaussian with covariance

    H_*=(a_*^(-1)I+B^(-1))^(-1).

Its covariance is at most `(b/a)H_*`, since centering at the Gaussian
conditional mean can only increase the quadratic second moment.
Differentiation of the Gaussian likelihood, justified by its integrable
Gaussian tails even for Borel f_j, gives

    D_t F=Cov(Y|T=t) B^(-1).                               (ICE5)

In the standardized coordinate z=(a_* I+B)^(-1/2)t, this has operator
norm at most C a_* sqrt(ell). Indeed write the conditional covariance
as `H_*^(1/2) D H_*^(1/2)` with `0<=D<=C I`; the two remaining factors
have norms at most sqrt(a_*) and sqrt(a_* ell). The latter identity
uses the commuting matrices H_*,B and

    H_* B^(-1)(a_* I+B)B^(-1)=a_* B^(-1).

The standardized T law is a bounded tilt of the standard Gaussian,
and hence has logarithmic Sobolev constant at most b/a, by the same
nonnegative entropy comparison used in EIC6. The elementary Herbst
calculation gives sub-Gaussian exponential moments for every centered
Lipschitz scalar function of z: apply that logarithmic Sobolev inequality
to exp(t phi/2), divide the resulting entropy inequality by t^2, and
integrate from zero. Here E F(T)=E Y=0. Applying the scalar conclusion
to all linear combinations of F and integrating an independent standard
Gaussian linear coefficient gives

    E exp(|F(T)|^2/[C a_*^2 ell]) <= C_d.

There is also the bound without the gain: conditional Jensen and the
original bounded Gaussian tilt give

    E exp(|F(T)|^2/(4a_*))
        <=E exp(|Y|^2/(4a_*))<=b 2^(d/2).

Use the first bound when a_* ell<=1 and the second otherwise. This
proves ICE4. No regularity of f_j or of the incoming phase law is used.

Since Q_j/q is uniformly bounded above and below, put

    zeta(u)=q u min(1,q u ell).

The same constants in ICE4 work with C zeta(u) for every incoming
history. Mixing the histories and using the convexity of exp(|.|^2)
therefore proves

    integral m exp(|D_m/m|^2/[C zeta]) <= C_d M.            (ICE6)

The identical statement holds for D_n/n and n. In particular
`integral |D_n|^2/n <=C zeta N`.

## ICE3. The relative current costs entropy, not the cap

Apply the entropy variational inequality between the probabilities
n/N and m/M to `|D_m/m|^2/(C zeta)`. ICE6 gives

    integral n |D_m/m|^2 <=C zeta[H(u)+N].                (ICE7)

For clarity this variational inequality follows from Jensen applied
under n/N to the logarithm of the density ratio times exp(test);
truncating the nonnegative test handles any unbounded value.
Combining ICE7 with the preceding D_n bound yields

    integral |K|^2/n <= C zeta(u)[H(u)+N]
                     <= C zeta(u)[H_hist+N].             (ICE8)

This is stronger than the direct cap estimate
`C zeta [N+(1/h)M]`. It applies to the ACTUAL mixture of incoming
histories. It does not claim that their posterior is constant or that
their entropy disappears. Only the centered increment is controlled.

If B<=A/h and 0<h<1, then

    H_hist+N <=N[1+log(M/(hN))].                          (ICE9)

For DBP's weights M<=2. After averaging the conditioned histories/clock,
concavity of `x log(2/(h x))` shows that a bounded expected N gives
an O(1+log(1/h)) bound, rather than O(1/h). DBP's compact accepted
receiver and finite base-channel rate give such a bound for the
expected recent mass at each physical time. No assertion that this
logarithmic factor alone pays an infinite physical-lag integral is made.

## ICE4. Exact entropy derivative and the sign of the Fisher term

Fix a positive terminal covariance S_* and take

    S(u)=S_*+theta q(1-u)L_0 L_0^T,      theta>0.           (ICE10)

The one-time SDK dilation law, with incoming history fixed, obeys
`partial_u P_(j,u)=-(1/(2u))div_v(Y P_(j,u))` in distributions.
Differentiating the common Gaussian observation in ICE10 therefore gives

    partial_u m=-(1/(2u))div_v D_m-(theta q/2)Delta_v m,
    partial_u n=-(1/(2u))div_v D_n-(theta q/2)Delta_v n.     (ICE11)

The Gaussian term is ANTI-HEAT because future observation variance is
being removed. Consequently the exact logarithmic entropy identity is

    H'(u)=(1/(2u))integral K.grad_v log r
                        +(theta q/2) F_v(u),
    F_v(u)=integral n |grad_v log r|^2.                   (ICE12)

The plus sign is essential: the Fisher term is an entropy EXPENDITURE
under removal of noise. It is not a negative dissipative term that may
be discarded. Positive smoothing, bounded-ratio approximation and the
usual Fisher bounds justify ICE12 on compact u subintervals; ICE8
then supplies its stated integrated bounds at the endpoints.

Young's inequality and ICE8 give the correctly signed rearrangement

    (theta q/4) F_v(u)
       <=H'(u)+C_theta [min(1,q u ell(u))/u][H(u)+N].      (ICE13)

A useful bound on the Fisher integral therefore requires the TRUE
entropy edge `H(1)-H(0)` and any chronological source or range terms.
ICE13 creates no free negative Fisher budget.

## ICE5. All fractions are paid on one current bridge

Let `ell_*=||L_0^T S_*^(-1)L_0||` and z=q ell_*. The Woodbury identity
gives

    ell(u)=ell_*/[1+theta q(1-u)ell_*].                    (ICE14)

For z<=1 the integral below is at most z. For z>1, split at
u_0=theta/(1+theta) and use
`min(1,q u ell(u))/u <=min(1/u,1/[theta(1-u)])`. Hence

    integral_0^1 min(1,q u ell(u))du/u
       <=C_theta min(1,q ell_*),
    C_theta=max(1,theta^(-1)log(1+theta)
                                +log((1+theta)/theta)).   (ICE15)

There is no artificial lower fraction cutoff and no terminal-fraction
logarithm in this estimate. Integrating ICE13 and using ICE3 yields

    (theta q/4)integral_0^1 F_v(u)du
       <= H(1)-H(0)
             +C_theta[H_hist+N]min(1,q ell_*).            (ICE16)

Both endpoints refer to this SAME actual incoming law and this SAME
future covariance. They cannot be assigned independently to frozen
priors at different physical times. At A intervals, the extra EWB
birth currents and their left/right sources must additionally be kept.

## ICE6. Exact remaining issue

ICE16 pays all fractions of the actual centered-increment current and
replaces a crude inverse-age cap by actual history entropy. Its small-q
gain is genuine. Nevertheless the stable clock integral has the critical
size

    integral_0^infinity min(1,q ell_*)nu(dq)=C ell_*^alpha.

For a future stable-clock scale over physical lag a, the negative
moment of order alpha is of order 1/a. A fixed upper q cutoff does
not remove this small-lag asymptotic. Thus simply summing the final
error in ICE16 still leaves the critical physical-lag issue from BCG6.

The entropy improvement in ICE8 is a possible additional input to an
actual signed chronology argument, not a proof that this critical term
telescopes. The terminal-start spatial trace, physical d tau terms,
and the distinction between predictable actual cohorts and terminal
Doob-weighted populations remain material obligations.
