# A midpoint insertion loss improves the generic Holder passive budget

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary candidate; independent audit requested.

This note improves HCB's prior-uniform 1/eta bound by a logarithmic
factor. It keeps the ENTIRE current-size/copied-horizon quadrant and
permits arbitrary priors, including atomic ones. The improvement is
consistent with PSR, which rules out every strict power improvement.
No actual-time source or overlap estimate is asserted here.

Inputs read and used: HCB,
`holder_colored_full_passive_budget_20261027a.md`
(`bc174b5a3033ba93eb9518e4b328b75780dd1621`), especially its exact joint
Gaussian likelihood and its fine/coarse horizon bounds; APB/SCM copied
inverse and logarithmic moments; FPC,
`full_phase_comparable_density_passive_budget_20261027a.md`
(`3ae08deb69254d862a0f7c3bc6887ec38d7f8bb9`) for the matrix-scale
comparison idea; PIP and PSR for the obstruction scopes. The matrix
energy telescope below needs NO density comparison hypothesis.

## LGM1. Full absolute and positive-part statements

Use HCB's exact frozen experiment in any dimension: a probability prior
P on a kinetic ball of radius R>0 in phase space; a single-valued color
F in [0,1] on its support; a copied covariance
Sigma_(h,b)=2b(C_h tensor I_d), with b in a fixed compact positive
interval; and the original passive first variation T evaluated using
the PRE-posterior. Current Gaussian maps may depend measurably on the
hidden state and q and satisfy HCB's fixed odd Lipschitz bound. This
includes the canonical directional maps of the full increment-even
stable-comparable kernel class. Put a=sigma/2 and nu(dq)=c_a q^(-1-a)dq.

Assume 0<eta<=a/2 and the kinetic Holder modulus

    |F(x,v)-F(y,w)|
      <=H [|x-y|^(eta/(1+sigma))+|v-w|^eta].

Let J_abs be the full integral of |T| over q,h,b,copy and the same
current-direction/auxiliary-mark measure as in HCB. Let J_+ instead
integrate T_+=max(T,0). Define

    L_eta=log(e/eta),
    ell_eta=log(e+L_eta),
    H_0=max(1,H R^eta).

Then

    J_abs<=C [1+(log H_0+ell_eta)/(eta L_eta^a)],          (LGM1.1)
    J_+  <=C [1+(1+log H_0)/(eta L_eta^a)].               (LGM1.2)

The constants depend only on HCB's fixed structural parameters, not on
the prior or its number of atoms. For bounded H R^eta, both bounds are
o(1/eta) as eta tends to zero. The second controls the full signed
current from above and has no extra iterated logarithm.

The absolute estimate does not discard negative charges. The positive
estimate uses the retained negative square only through the exact
current identity and a pointwise upper bound; it makes no claim that
one insertion loss controls a current by a uniform positive power.

## LGM2. A Gaussian midpoint controls readout variance conditional on truth

At a fixed positive covariance Sigma, let m_Sigma be the posterior color
and let

    Risk(Sigma)=E|F(Z)-m_Sigma(Z+G_Sigma)|^2,
    ell(Sigma)=Risk(Sigma)-Risk(Sigma/2)>=0.

Here G_Sigma is independent Gaussian of covariance Sigma. Since F lies
in [0,1], 0<=ell<=Risk<=1/4. Let G,W be independent Gaussians with
covariance Sigma/2 and put

    U=Z+G,       Y_+=U+W,       Y_-=U-W.

Each chain Z -> U -> Y_+ or Y_- is a Gaussian observation degradation.
Conditional expectation and orthogonality therefore give

    E|m_(Sigma/2)(U)-m_Sigma(Y_+)|^2=ell,
    E|m_(Sigma/2)(U)-m_Sigma(Y_-)|^2=ell.

Conditionally on Z, Y_+ and Y_- are INDEPENDENT observations with
covariance Sigma, because G+W and G-W are jointly Gaussian with zero
cross covariance. Thus, defining

    g_Sigma(Z)=E[m_Sigma(Z+G_Sigma)|Z],

one obtains

    E|m_Sigma(Z+G_Sigma)-g_Sigma(Z)|^2<=2ell.             (LGM2.1)

Indeed the left side is one half of the expected squared difference
of the two independent readouts, and the two midpoint losses bound
that difference by 4ell. This argument is exact for arbitrary priors;
it does not compare two posteriors under a false independent jump law.

## LGM3. The original state-dependent current is logarithmically controlled

Write A=(e_v^T C^(-1)e_v)^(-1) at the fixed scalar copied covariance,
so E_v^T Sigma^(-1)E_v=(2bA)^(-1)I_d. For a current J=T_Z(B_q), compare
the JOINT laws (Z,J,O) with O=Z+G_Sigma and O=Z+G_Sigma+E_v J.
The likelihood ratio and Renyi exponent are exactly HCB2:

    ||likelihood||_(L^s(reference))<=C,
    r=s/(s-1)<=C(1+q/A).

The mark retains its true conditional law given Z. Apply Holder to the
bounded function

    U(Z,O)=|m_Sigma(O)-g_Sigma(Z)|^2,       0<=U<=1.

Equation (LGM2.1) gives

    E_shifted U<=C (2ell)^(1/r).

Using g_Sigma(Z) between the pre- and post-readouts therefore proves

    D:=E|m_Sigma(O_post)-m_Sigma(O)|^2
                         <=C (2ell)^(c/(1+q/A)).         (LGM3.1)

The constants can absorb harmless changes in the positive exponent c.
If ell=0, this argument gives D=0 for every finite q and all currents
vanish; subsequent logarithms use the limiting convention Phi(0)=0.

The exact quadratic identity is

    T=2E[(F-m_Sigma(O))(m_Sigma(O_post)-m_Sigma(O))]-D.

Since all colors/readouts are bounded, |T|<=3sqrt(D). The ORIGINAL
centered small-current Gaussian translation estimate also gives
|T|<=C min(1,q/A), independently of the prior. Combine these with
(LGM3.1), setting k=q/A and s_ell=log(1/(2ell)), to obtain

    |T|<=C min(k,1,exp[-c s_ell/(1+k)]).                  (LGM3.2)

For a in (0,1), direct integration yields

    integral_0^infinity k^(-1-a)
           min(k,1,exp[-c s/(1+k)])dk <=C(1+s)^(-a),     (LGM3.3)

uniformly for s>=log 2. On k<=1 integrate min(k,exp(-cs/2)); its
integral decreases exponentially in s. On k>=1 use exp(-cs/(2k))
and substitute u=s/k. Consequently, with the increasing concave
function

    Phi_a(l)=[log(e/l)]^(-a) for 0<l<=1/4,
    Phi_a(0)=0,

one has the FULL current-size estimate

    integral nu(dq)|T|<=C A^(-a) Phi_a(ell(Sigma)).        (LGM3.4)

Concavity on [0,1/4] follows by differentiating: its second derivative
has the sign of a+1-log(e/l), which is negative there.
This logarithmic loss is consistent with RGI's rare-posterior scale;
PIP rules out replacing it by a prior-uniform fixed positive power.

There is a useful stronger positive-current version. Put
r_0=Risk(Sigma) and theta=(1-a)/2. The exact identity gives

    T_+<=2sqrt(r_0 D).

For k<=1 combine the centered k bound with
C sqrt(r_0)exp(-c s_ell/2); its current integral is at most
C r_0^theta exp(-c' s_ell). For k>=1 the same calculation as above
costs C sqrt(r_0)(1+s_ell)^(-a), which is at most
C r_0^theta(1+s_ell)^(-a). Hence

    integral nu(dq) T_+
       <=C A^(-a) Risk(Sigma)^theta Phi_a(ell(Sigma)).     (LGM3.5)

If r_0=0 the current vanishes and this expression is zero.

## LGM4. A matrix-scale insertion budget for ANY prior

Fix a unit-horizon copied C and amplitude b. Put

    Sigma_h=2b h^(2/sigma)(D_h C D_h tensor I_d),
    D_h=diag(h,1),
    K=||C||/lambda_min(C),
    H_* =max(2,(4K)^(sigma/2)).

The direct matrix comparison from FPC3 gives

    Sigma_(h/H_*)<=Sigma_h/4,
    Sigma_(H_* h)>=4 Sigma_h.

Let E(Sigma)=Var(m_Sigma(Z+G_Sigma))=Var(F)-Risk(Sigma).
It decreases in positive matrix order by conditional variance. Therefore

    ell_h:=ell(Sigma_h)
       <=E(Sigma_(h/H_*))-E(Sigma_(H_*h)).

Integrating in dh/h and canceling the shifted logarithmic intervals,
exactly as in FPC3 but with no spatial density hypothesis, gives

    integral_0^infinity ell_h dh/h
                                      <=2 log(H_*) Var(F).             (LGM4.1)

For a Holder color and compact prior, as Sigma_h tends to zero the risk
tends to zero by the continuous comparison estimator F itself. At large
covariance, the normalized means of the compact hidden support vanish,
so the Gaussian channel tends in total variation to an observation
independent of Z; thus E(Sigma_h) tends to zero. These justify both
endpoint values in the shifted-integral proof. The weaker upper bound
by Var(F) would suffice even with an unresolved latent color at a
coincident physical state.

The scalar Schur complement scales as A_h=h^(1/a)A_1. Moreover
log(H_*)<=C(1+log||C||+|log lambda_min(C)|). Copied inverse moments
and logarithmic trace moments therefore yield the WEIGHTED budget

    integral db/b E_copy [A_1^(-a)
                  integral_0^infinity ell_h dh/h] <=C.   (LGM4.2)

The same copied law has finite weighted mass

    W=integral db/b E_copy A_1^(-a)<infinity.

Only marginal covariance scaling at each h is used. Because all
quantities to be integrated are nonnegative, Tonelli permits its use
in this full-budget argument.

## LGM5. Absolute budget: concavity on a finite logarithmic window

Normalize R=1 by HCB's kinetic dilation. For 0<h<=1, the already proved
HCB estimate is

    B_abs(h):=integral nu(dq) db/b E_copy |T|
       <=C h^(-1) min(1,H_0^(2(1-a)) h^(eta(1-a)/a)).     (LGM5.1)

For h>=1, HCB's compact-support estimate gives B_abs(h)<=C h^(-2).
These remain the controls on the two extreme horizon tails.

On a logarithmic interval e^(-S)<=h<=1, equations (LGM3.4) and
(LGM4.2), followed by Jensen for Phi_a with weighted measure
A_1^(-a) dh/h dP_copy db/b, give

    integral_(e^(-S))^1 B_abs(h)dh
                       <= C S/[log(e+S)]^a,             (LGM5.2)

after adjusting C for bounded S. Indeed this measure has mass WS
and its integral of ell_h is bounded by a structural constant. Its
average insertion loss is therefore O(1/S); concavity is essential
here. This step would be false if a different optimizing prior or
record measure were chosen at each horizon; the prior is fixed.

Put c_*= (1-a)/a and select

    S=[2a log H_0 + ((a+1)/c_*) ell_eta]/eta.

The small-h integral in (LGM5.1) is at most

    C eta^(-1) H_0^(2(1-a)) exp(-c_* eta S)
          <=C/[eta (e+L_eta)^(a+1)].                    (LGM5.3)

Also log(e+S)>=c_a L_eta for the admitted eta range, and
S<=C_a(log H_0+ell_eta)/eta. Combining (LGM5.2), (LGM5.3), and the
coarse h>=1 integral proves (LGM1.1). It is important that the Holder
power tail (LGM5.1) was retained: the logarithmic insertion bound alone
need not be integrable as h tends to zero.

## LGM6. Positive budget: use the risk as an integrable weight

For 0<h<=1 consider instead the measure

    dmu=A_1^(-a) Risk(Sigma_h)^theta
                                  dh/h dP_copy db/b,
    theta=(1-a)/2.

The Gaussian comparison estimator used in HCB gives

    Risk(Sigma_h)
      <=min(1,C H_0^2
          [M_(2,1)^(eta/(1+sigma))+M_(0,1)^eta] h^(eta/a)).

All mixed moments needed after raising this to theta are uniformly
finite for 0<eta<=a/2: Cauchy--Schwarz requires only the positive clock
power 2eta theta<a. As in HCB4, taking the two separate bounds for
the minimum and then integrating h gives

    mu(total)<=C(1+log H_0)/eta.                         (LGM6.1)

Because Risk^theta<=1, equation (LGM4.2) also gives

    integral ell_h dmu<=C.                              (LGM6.2)

Apply concavity of Phi_a under this measure to (LGM3.5). If its mass is
bounded, the result is structural. Otherwise it is at most its mass
divided by the a-th power of the logarithm of that mass. The function
M/[log(e+M)]^a is increasing, so (LGM6.1) yields

    integral_0^1 (full positive current) dh
          <=C [1+(1+log H_0)/(eta L_eta^a)].             (LGM6.3)

The h>=1 part is bounded by HCB's absolute coarse tail. This proves
(LGM1.2). Restoring the prior's kinetic radius changes H to H R^eta
and leaves the q/h clock measure invariant, exactly as in HCB6.

## LGM7. What this improves, and what it does not

The midpoint identity produces a local insertion debit while the
state-dependent current remains under its true JOINT Gaussian law.
The Renyi exponent is allowed to deteriorate with q/A. Its full-q
integral is logarithmic, in agreement with PIP and RGI rather than
in conflict with their rare-event amplification.

For fixed Holder seminorm, the full absolute budget is
O(loglog(1/eta)/(eta log(1/eta)^a)); the positive budget is
O(1/(eta log(1/eta)^a)). These are strict o(1/eta) improvements, but
not strict power improvements. PSR's lower bound
c/[eta log(1/eta)^(1+a)] is consistent with both.

The theorem is prior-uniform, yet remains a FROZEN experiment. In
particular it is not an estimate of the small actual solution-energy
factor in CIC, nor a proof that the physical-time prior derivative
has been paid. In regimes where an actual reduction requires only
eta times this budget, the displayed logarithmic gain would be
sufficient; no such reduction is asserted without its other terms.
The exact original all-order Holder target remains open here.
