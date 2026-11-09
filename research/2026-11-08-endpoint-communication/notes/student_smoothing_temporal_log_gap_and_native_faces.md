# Finite-moment smoothing isolates a temporal transport covariance

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: STP.
Status: **auxiliary exact temporal reduction; independent audit requested.**
The normalized transport covariance identified below is not bounded.

This note uses ONE fixed complete SCS law, independent of the auxiliary
copy horizon. It supplies a finite-first-moment version of the SCS
kernel, retains the temporal comparison faces, and pays the native fine
logarithmic face using the full clipped jump-energy budget. The smooth
comparison is an observation of the same physical prior; it is not an
assertion that physical descendants retain a convolution factor.

## 1. A finite-moment kernel preserves the SCS construction

Fix `0<sigma<2`, and replace the additive stable density in SCS by

    p_H(w)=c_(d,sigma) H^(-d)
                  (1+|w|^2/H^2)^(-(d+sigma+2)/2).          (STP1)

Its normalization is chosen so that its integral is one. Direct
differentiation and the change of variables `w=H z` give

    |D^m p_H|<=C_m H^(-m)p_H,       m=0,...,4,
    p_H(w)<=C H^sigma |w|^(-d-sigma),
    int |w|p_H(w)dw<=C H.                                  (STP2)

The first inequality also gives uniform relative moderation under
translations of size at most H. No external heat-kernel estimate is
needed for these explicit algebraic facts. The tail exponent is
`d+sigma+2`; it is intentionally lighter than the stable tail.

Every step SCS2--17 and SCS20--28 uses only the first two bounds in
STP2, relative moderation, positivity, evenness, and unit mass. Thus
the same construction applies to STP1, with modified structural
constants. In detail, fix `H=B R`, take B sufficiently large, and set

    r[q](w)=L_(q,<=R)p_H(w),
    f=c_f lambda_* H^(-sigma),
    h[q]=f p_H-r[q],
    q=k+omega h[q]/nu,                0<omega<=1.            (STP3)

The contraction yields

    0<=h[q]<=lambda_* nu/2,
    int h[q]=f,
    (1-delta)f p_H<=h[q]<=(1+delta)f p_H,
    delta=kappa_sm/f<=1/2,
    kappa_sm=C Lambda_* R^(2-sigma)H^(-2).                   (STP4)

Here k is the original actual TSC multiplier, and q is the complete
new multiplier. The source is an actual subchannel of that original
law. The finite-channel likelihood

    W_t=exp(-omega f t)(1+omega)^(N_h(t))

gives the complete q law. As in SCS, its second-moment constant is
`exp(omega^2 f t)`, which is not asserted to be uniform in H. Instead,
the strict TSC drift directly retains at least half of its original
full-curvature margin, so the native AHB budgets on this q law have
uniform structural constants. The source has its true POSTvalues,
and no exit has been deleted. The original flag has rate `(1+omega)f`
on the q law; further thinning realizes its rate-f h channel there.

This note keeps R,H,omega fixed before the native alpha limit. It
does not select different q laws at different copy horizons.

## 2. The exact convolved phase equation

Let `mu_t` be the actual tagged phase law under this complete q law.
Use the standard reflected future kinetic copy `k_tau` from SFC,
with fixed additive reference amplitude `0<A<lambda_*`. Write

    rho_i(t,tau)=mu_t^i*k_tau,
    b=rho_1/rho,        r=Risk(rho),
    P_i=rho_i*_v p_H,
    B=P_1/P,           r_P=Risk(P),
    D=partial_t-partial_tau.                              (STP5)

The copy is unrevealed. The additional random velocity W with density
p_H is independent of all physical and copy histories and is also
unrevealed. Its observation is `O'=Z_t+G_tau+(0,W)`.

For a smooth compact phase test, let J_q be the copied forward action
of the ACTUAL full row, retaining the incoming physical history:

    J_(q,i)(o)=E_(Q^q)[1_(I=i) L_(q_t)k_tau(o-Z_t)].

SFC's reflected-kernel equation gives, in distributions,

    D rho_i+v dot grad_x rho_i=J_(q,i)-A L_nu rho_i.        (STP6)

Define the finite vector measures/densities

    M_(H,i)(x,v)=int w p_H(w)rho_i(x,v-w)dw.                (STP7)

Their total variation is at most `C H` by STP2. Since

    (v dot grad_x rho_i)*_v p_H
                 =v dot grad_x P_i-div_x M_(H,i),

convolving STP6 gives the EXACT identity

    D P_i+v dot grad_x P_i
       =J_(q,i)*_v p_H-A L_nu P_i+div_x M_(H,i).           (STP8)

The q in the first term stays attached to its genuine physical
history. No coefficient is evaluated at a fictitious displaced state.
The identity is not a claim that a state-dependent operator commutes
with convolution; only its fixed incoming-row distribution is
convolved.

## 3. Information balance and the explicit transport covariance

For a tagged probability density a, write

    E(a)=int a_1^2/a,       Risk(a)=pi_1-E(a).

Let T_q be the usual full q residual information current on rho,
including the subtraction of the reference copy row A. Let `T_q^H`
be the SAME latent-row residual current on the enlarged prior
`(Z_t+(0,W),I,physical history,W)` with copied density P. Then STP6--8
and the perspective derivative imply

    D E(rho)=T_q,
    D E(P)=T_q^H+W_H,                                    (STP9)

where the additional signed term is

    W_H=-2 int (M_(H,1)-B M_H) dot grad_x B
       =-2 int P Cov(I,W | O') dot grad_x B.               (STP10)

In particular, T_q^H is NOT the pure smoothed-core tensor current
T_sm from SCS. It contains the full actual q row and its copy
subtraction. The construction neither replaces q by a receiving-state
coefficient nor adds the explicit SCS source a second time.

At a positive copy floor, the copy's relative spatial score bounds
grad_x B, and STP7 makes STP10 absolutely integrable. Thus no first
moment of the physical velocity is required. SFC's original transport
cutoff argument uses the sub-sigma physical moments; the additional
kernel has all those moments and a finite first moment, so the same
cutoff passage applies to P. The NEW commutator flux itself has finite
total variation. This is the reason for the Student kernel in STP1:
an untruncated stable W has no first moment when sigma<=1.

The vertical relative scores of both P_i can fall on p_H, or
independently on the joint copy. Consequently their scale is
`max(H,tau^(1/sigma))`. The CBR positive-current argument, which allows
arbitrary attached even latent multipliers in the structural interval,
therefore gives

    (T_q^H)_+/r_P<=C/(H^sigma+tau).                        (STP11)

One can use the stronger bound with the positive part before all
observation and jump integrations. There is no physical-age
propagation in STP11: P is the instantaneous enlarged observation.

## 4. Exact relative-information balance and source coercivity

Common additive velocity convolution is a Markov channel, so

    Delta=E(rho)-E(P)=r_P-r>=0.

Subtracting STP9 gives

    D Delta=T_q-T_q^H-W_H.                                (STP12)

Let G be the true SCS rate-f birth from the SAME q-law prior and put
`R_G=int G(b-beta_G)^2`, where `beta_G=G_1/G`. SCS27 applies unchanged:

    S_h<=omega kappa_sm r
         -omega(f-kappa_sm)Delta-omega f R_G,
    T_q=T_k+S_h.                                         (STP13)

Here T_k uses the original-row convention on the weighted prior.
Combining STP12--13 yields the useful exact-direction inequality

    D Delta+omega(f-kappa_sm)Delta+omega f R_G
       <=T_k-T_q^H-W_H+omega kappa_sm r.                   (STP14)

Thus both the smooth observation information loss and the TRUE birth
refit remain in the temporal comparison. STP14 does not give either
sign to W_H and does not bound the original current on its own.

## 5. Logarithmic identity, including every time and copy face

For eta>0 define

    ell=log[(r_P+eta)/(r+eta)]>=0.

Since the tag masses are fixed, STP9 gives

    T_q/(r+eta)=(T_q^H+W_H)/(r_P+eta)+D ell.               (STP15)

For a rectangle `[a,b] x [tau_0,H_c]`, the integrated D ell is
EXACTLY the four-face expression

    int_(tau_0)^(H_c)[ell(b,tau)-ell(a,tau)]d tau
       +int_a^b[ell(t,tau_0)-ell(t,H_c)]dt.                (STP16)

In particular the physical initial and terminal faces cannot be
dropped if one uses this rectangle. They have no asserted favorable
sign.

For the characteristic diagonal `t=L-tau`, STP15 instead reads

    int_(tau_0)^(H_c) T_q/(r+eta)d tau
       =int_(tau_0)^(H_c)(T_q^H+W_H)/(r_P+eta)d tau
           +ell(L-tau_0,tau_0)-ell(L-H_c,H_c).             (STP17)

The endpoint populations have DIFFERENT physical times. Averaging L
over a late interval J retains the fine strip `J-tau_0` and the coarse
strip `J-H_c`; neither is replaced by J. The two L-side boundaries of
this diagonal strip have zero D flux. Thus STP17 is not a rectangle
calculation with two discarded physical edges.

## 6. The native full jump budget pays the fine smoothing face

Keep H fixed, take a bounded physical horizon T, and let
`F=clip_[0,1]U_alpha` on the actual complete q law. AHB and the strict
drift margin in STP4 give

    sup_(t<=T) E|I-F(t,Z_t)|<=C D_alpha(T),
    E int_0^T int q_t(w)|F(t,Z_t+(0,w))-F(t,Z_t)|^2
                         nu(dw)dt<=C D_alpha(T).          (STP18)

At zero copy, F at the TRUE displaced phase point is a common
predictor for the smooth prior. The squared triangle inequality and
STP2 therefore imply, for every subinterval J_0 of [0,T],

    int_(J_0) r_P(t,0)dt
       <=int_(J_0) E int p_H(w)|I-F(t,Z_t+(0,w))|^2dw dt
       <=C[|J_0|+H^sigma]D_alpha(T).                      (STP19)

Here the coefficient lower bound pays the p_H-weighted second square
by the full ACTUAL jump energy in STP18. This argument uses neither a
new law from the displaced point nor a receiving future budget.

For fixed alpha and eta, the approximate-identity property of k_tau
and bounded-continuous approximation of predictors give

    r_P(t,tau)->r_P(t,0)       for each fixed t,

without an assumed phase density of mu_t. All risks are at most 1/4.
Changing variables `t=L-tau` before applying dominated convergence
handles the moving late strip: its endpoint slivers cost O(tau),
and after division by eta they cost O(tau/eta). Therefore

    limsup_(tau_0 downarrow 0) int_J ell(L-tau_0,tau_0)dL
       <=(C/eta)[|J|+H^sigma]D_alpha(T),                 (STP20)

provided the fine strip stays in [0,T]. We used only
`ell<=r_P/eta`. The limit is taken at fixed alpha,eta,H first; a
sufficiently small tau_0(alpha) can then be selected.

For example, use `J=[2,3]`, `H_c=1`, `T=3`, and
`eta=alpha^theta`, `0<theta<1`. Then the averaged fine face in STP17
is `O_H(alpha^(1-theta))+o(1)`. The coarse face is nonnegative ell
and enters with a MINUS sign. It remains explicitly in STP17.

## 7. The native pressure is forced into the transport covariance

The q-law structural stable bounds and its fixed initial tagged law
give a uniform positive coarse-copy risk on the actual physical
strip `[1,2]`, as in the standard native CBR/LHP pressure argument.
The near-binary physical predictor from STP18 gives the small fine
risk on `[2-tau_0,3-tau_0]`. Consequently, with the limit order just
stated,

    int_2^3 int_(tau_0(alpha))^1 T_q/(r+eta)d tau dL
                    >=theta log(1/alpha)-C.                (STP21)

The full physical row here is q, not the original MRP law. Its direct
native estimates, rather than a small likelihood-variation bound,
justify this assertion even when f is large.

STP11 gives the alpha-independent bound

    int_2^3 int_(tau_0)^1 T_q^H/(r_P+eta)d tau dL
                    <=C log(1+H^(-sigma)).                 (STP22)

Combining STP17 and STP20--22, and dropping only the favorable coarse
`-ell` term when estimating the right side from above, proves

    int_2^3 int_(tau_0(alpha))^1 W_H/(r_P+eta)d tau dL
       >=theta log(1/alpha)
            -C[1+log(1+H^(-sigma))]-o_H(1).               (STP23)

Thus a hypothetical native sharp failure must create this normalized
SIGNED spatial transport covariance, on one actual q law, even after
the fine smooth comparison face and the smooth latent-row current
have been paid. This is a necessary-pressure reduction, not an upper
bound or a contradiction. The instantaneous comparisons excluded by
IRF are not substituted for the missing temporal estimate.

The next concrete obligation is an upper bound for the left side of
STP23 using the live field's native finite-variation and jump budgets,
possibly together with STP13's two genuine source debits. No such
upper bound is established here. Replacing the vertical smoothing by
a transported shear may remove STP10, but then its broad relative
scores in the actual jump direction require a separate proof.

## Frozen inputs

- SCS `176e26ec590b4dd831d8177e4dd8cd16b7e81a69`.
- MAS `52b04ca379551a62d9a52c362027edb4f80258ac`.
- AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- SFC `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- CBR `5dd3b3572b229db29b7b87e036d95964a0d24507`.
- LHP `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- IRF `544486f847b9bffc2f1df555d93b35a1579c6145`.
