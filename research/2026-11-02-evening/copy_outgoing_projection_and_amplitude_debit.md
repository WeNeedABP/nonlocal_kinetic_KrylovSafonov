# Outgoing spatial projection: exact residual current and the amplitude-debit gate

Date: 2026-11-02. Author: `/root/copy_current`.
Status: complete auxiliary reduction and frozen-current estimate;
independent audit requested. No target closure is claimed.

This note tests the projection proposed by `/root` after RFX and LVM.
It uses the actual original law and the original immutable binary label I.
The reflected additive copy is exactly SFC's copy, not an additional
state-dependent heat kernel. The key distinction is between changing a
noise amplitude at a FIXED hidden shear and changing the shear itself.

## OCP1. The actual focal process and its clock

Let X'=V under the actual adapted increment-even row K_t(w), with
lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma).
Fix a deterministic terminal s and put h=s-t>0. Pathwise integration by
parts gives

    Y_t^s=X_t+(s-t)V_t,       dY_t^s=(s-t)dV_t.       (OCP1.1)

There is no kinetic drift left. This statement needs no global velocity
first moment: cadlag V is bounded on each compact path interval, the
ordinary integral defining X exists, and deterministic multiplication
is legal for the velocity semimartingale. The change from the original
truncation to the projected truncation contributes zero drift by
increment evenness.

At h>0 the actual projected jump measure has density

    Ktilde_(t,s)(u)=h^(-d) K_t(u/h),
    lambda h^sigma |u|^(-d-sigma)
       <=Ktilde<=Lambda h^sigma |u|^(-d-sigma).       (OCP1.2)

The deterministic operational clock is
u_s(t)=integral_0^t (s-r)^sigma dr. Its inverse makes Y^s an adapted
uniformly stable-comparable d-dimensional pure-jump process. This is
an exact projection of the original law, not a replacement law. Its
effective row after conditioning on Y^s can depend on the original
initial label; the two colored populations do not thereby obtain one
common projected state field.

The focal transform itself is inherited: PTC5 in
`research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`
(blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`) already gives the
scalar linear projection and its operational clock. The present use is
the following unrevealed stable observation and its exact information
current. In particular, no endpoint density theorem is inferred from
the clock: STC6 in
`research/2026-11-01-window/lower_activity_stable_singular_terminal_construction.md`
(blob `2f8cbf2760559d6748103b552b29e356fe60413d`) uses the SAME focal
transform to construct an actual common-field law with a singular
terminal position. That diagnostic does not carry a persistent binary
spatial label and does not refute the target.

## OCP2. An outgoing observation of the full reflected copy

Let (G_h^x,G_h^v) have SFC's reflected additive kinetic stable law,
with Levy measure A integral_0^h (D_(-r))_#nu_sigma dr,
0<A<=lambda/2. Under the linear map P_h(x,v)=x+h v,

    G_h^x+h G_h^v =_law H_h,
    Levy(H_h)= A h^(1+sigma)/(1+sigma) nu_sigma.       (OCP2.1)

Indeed the projected mark from slope -r is (h-r)w, and its stable
intensity integrates to A integral_0^h (h-r)^sigma dr. Write kappa_h
for this d-dimensional stable density. It is also the spatial marginal
of the reflected copy and satisfies

    partial_h kappa_h=A h^sigma L_x kappa_h.          (OCP2.2)

Its natural radius is r_h comparable to A^(1/sigma) h^(1+1/sigma).
Define the outgoing observed densities and posterior by

    p_S(t,h,y)=E kappa_h(y-X_t-h V_t),
    q_S(t,h,y)=E[I kappa_h(y-X_t-h V_t)],
    b_S=q_S/p_S,       E_S=integral b_S^2 p_S.

This is exactly the observation O_x+h O_v of the full copied phase.
Consequently J_S=E_Z-E_S>=0 pointwise. The h-dependent projection must
nevertheless be retained when differentiating or comparing horizons.

## OCP3. Pure residual-current balance, with no transport boundary

Put D=partial_t-partial_h. On a line s=t+h, OCP1.1 cancels the entire
ballistic derivative before expectation is taken. The physical jump
term shifts the observed spatial point by h w; the decreasing future
noise contributes -A h^sigma L_x. Thus

    D p_S= E integral [kappa_h(y-X-hV-hw)
                      -kappa_h(y-X-hV)] K_res,t(w)dw,
    D q_S= E I integral [kappa_h(y-X-hV-hw)
                        -kappa_h(y-X-hV)] K_res,t(w)dw,
    K_res=K-A |w|^(-d-sigma).                         (OCP3.1)

The integrals have their symmetric second-difference interpretation.
The row is still the genuine old hidden row. On a positive-h rectangle,
the L1 norm of each right side is at most C/h: use the full even row,
the stable density's second spatial derivative, and
integral min(1,|h w|^2/r_h^2)|w|^(-d-sigma)dw=C/h.
This supplies an L1 characteristic equation and the bounded-perspective
chain rule without any separate global velocity moment. It also shows
that there is no spatial transport cutoff term to discard here.

For O=X+hV+H_h, the exact old-posterior current is

    T_out(t,h)=E integral K_res,t(w)
       {2I[b_S(O+h w)-b_S(O)]
             -[b_S(O+h w)^2-b_S(O)^2]}dw.           (OCP3.2)

Then

    D E_S=T_out.                                    (OCP3.3)

All four physical-time and copied-horizon faces follow by ordinary
integration of this identity. For a weight w(t,h) satisfying Dw=0,
there is no bulk derivative of the weight. In particular the exponential
weight used in EWR is legal. Comparison with the full SFC balance gives

    T_full=T_out+D J_S.                              (OCP3.4)

This is an exact scalar spatial-current reduction. It is not a favorable
sign estimate: a coefficient covariance remains inside K_res,t in
OCP3.2, and its two colored conditional projected rows need not agree.

## OCP4. The existing capped spatial trace pays the outgoing lower face

Use PST5's actual weighted receiver, capped at one, and its original
spatial predictor q_R(t,x). The same estimate on the good incoming
subset holds, and both discarded flags cost C R^(-sigma), independently
of the classifier threshold. Only the observation perturbation changes:

    (X+hV+H_h)-X=hV+H_h.

For S=log(1/h), choose the classifier threshold epsilon=c_sigma alpha S
with a sufficiently small fixed positive constant. PST's original sharp
spatial modulus then separates its near-zero and near-one sets by a
radius at least C exp(-S/4), in the same logarithmic window
S_0<=S<=c/alpha. A changed fixed constant in the window is harmless.
The actual weak-sigma velocity tail and stable noise tail give

    P(|hV|>c h^(1/4))<=C h^(3sigma/4),
    P(|H_h|>c h^(1/4))<=C h^(1+3sigma/4).            (OCP4.1)

Initial V is bounded in the sharp family. For h below a fixed structural
threshold it can be absorbed into the first bound. These are ordinary
physical-time probability estimates, and require no first moment.
The same classifier proof as PST consequently yields

    integral_0^T Var(I | X_t+hV_t+H_h) dt
       <=C[R^sigma/S+R^(-sigma)+exp(-c S)].          (OCP4.2)

Here the left side means expected conditional variance at each time.
Choosing R^sigma=sqrt(S) gives C S^(-1/2). In particular, for every
fixed p>0 and h_alpha=alpha^p, the outgoing risk and the lower face
integral J_S(t,h_alpha) both tend to zero. This result does not assert
monotonicity of outgoing information in h; for horizons beyond the
displayed window it does not use PST's spatial-noise monotonicity,
because the outgoing hidden shear changes with h.

The positive initial copied-risk block used in EWR is also available
directly for this observation: compact initial phase support gives
compact X_0+hV_0 on a fixed positive h block, and positivity of kappa_h
gives uniform overlap there. Thus any sharp failure family forces a
strictly positive weighted integral of T_out after the genuine faces
are paid. This is a new form of the same remaining obligation, not an
upper estimate for that integral.

## OCP5. A better d-dimensional frozen-current exponent

Fix one actual (t,h), but retain its whole hidden state, initial label,
and original row. Keep the hidden variable S_h=X+hV FIXED. Let

    E_theta(t,h)=information from S_h+H_h^(theta),
    Levy(H_h^(theta))=theta Levy(H_h),
    R(t,h)=E I^2-E_1(t,h),
    e_amp(t,h)=E_(1/2)(t,h)-E_1(t,h)>=0.

The half-amplitude law is a genuine independent convolution factor of
the full spatial law, so its pointwise relative score gives

    integral p_S |grad b_S|^2 <= C r_h^(-2) e_amp.   (OCP5.1)

The isotropic stable spatial density has polynomial translation ratio
exponent M=d+sigma. This improves the full kinetic-copy exponent
2(d+sigma), but applies only at this fixed hidden shear. Repeating the
exact signed pairing of VPP2 and OVP4, now with increments h w, gives
for a mark cutoff |h w|<=L r_h, L>=1,

    [T_small]_+ <= C h^(-1) L^((d+2)/2)
                                         sqrt(R e_amp),
    [T_large]_+ <= C h^(-1) R L^(-sigma).            (OCP5.2)

For clarity, the score integral is C/h, and the small-mark posterior
energy is at most C h^(-1) L^(M+2-sigma) e_amp; M+2-sigma=d+2.
The large-mark bound retains the favorable sign and charges only the
old posterior residual, exactly as VPP3. No shifted-risk likelihood
factor is introduced on that region. Optimize L to obtain

    [T_out(t,h)]_+
      <=C h^(-1) R(t,h)^(1-gamma) e_amp(t,h)^gamma,
    gamma=sigma/(d+2+2sigma).                       (OCP5.3)

The statements include singular original priors and random immutable
labels. A label need not be a function of S_h: the posterior chain
and the paired current identities apply on the complete hidden state.
The residual row remains nonnegative and even. This is a direct physical
current bound, without a Gaussian-channel decomposition.

## OCP6. Why this exponent does not close the projected rectangle

The debit e_amp changes only the noise amplitude while keeping X+hV
fixed. It is NOT E_S(t,h/2)-E_S(t,h): that latter expression changes
both the noise and the latent projection. In particular outgoing
information need not be monotone in h. A compact two-point calibration
makes this explicit: in one dimension put equal binary masses at
(X,V)=(0,0) and (1,-1). At h=1 their projected means coincide, so the
uncentered E_S equals 1/4 and its centered information
Var(E[I|S]) is zero. For h>1 sufficiently close to one the translated
stable observations distinguish the two means, so E_S is strictly
larger than 1/4. This is a frozen observation
calibration, not an actual kinetic counterexample.

Accordingly the exact OVP identity
integral [E(h/2)-E(h)]dh/h=(log 2)Var(I) cannot simply be applied to
e_amp. Neither can one bound this projected debit by the full-phase
debit solely from data processing: the full coarser observation can
retain extra coordinates that resolve an ambiguity in the projection.
The changing projection must be accounted for by an actual estimate.

The inherited projected-clock notes already isolate this issue:

* PHR, `research/2026-10-30-second-window/clock_projected_hardy_and_telescope_obstruction.md`,
  blob `82d33dfdfc3066e424927c2e79c8fabc19fcc841`, proves a divergent
  projected amplitude rectangle for genuine stable-comparable shell
  rows with a deliberately frozen pre-jump prior. It does not refute
  an estimate that uses actual kinetic evolution.
* ABR, `research/2026-10-30-second-window/clock_actual_baseline_projected_rectangle.md`,
  blob `169f41f65ca49f716217f53082e16bb48071d6ca`, pays that rectangle
  quadratically at the translation-invariant actual reference law by
  directional Fourier/Plancherel velocity mixing. It explicitly leaves
  arbitrary-row nonlinear transfer unproved.

Even if a suitable shift-debit telescope were supplied, the exponent
in OCP5.3 is strictly below one third for every d>=1 and sigma<2.
Thus PST's global logarithmic power one half would still not cross
the summability condition beta+gamma>1 established in STS. The reduced
dimension improves the frozen interpolation constant but does not
itself cross that threshold. The actual route left by this note is a
signed projected-current estimate, or a stronger same-law amplitude
budget using the physical evolution and the original small-source
information. The full exact Holder target remains unresolved.
