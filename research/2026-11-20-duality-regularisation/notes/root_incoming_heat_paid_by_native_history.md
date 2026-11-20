# The finite incoming heat debit is paid on the same frozen native history

Date: 20 November 2026. Author: root.
Status: written auxiliary theorem, independent review pending. No strict
coarse communication inequality or unrestricted Hölder theorem is claimed.

## 1. Exact inputs and the issue addressed

The finite frame inequality in
`root_convex_height_observer_and_finite_frame.md`, source
`ed9a28cceb10c0c65171f68427f377a52c65ff9e`, replaces the complete nonlinear
frame/capacity debit by the incoming Gaussian heat increment. The present
note bounds THAT increment on the same frozen-pre-feature mirror history.
This is not an assertion that the incoming Fisher integral equals the
actual height bridge Fisher integral.

Complete original source versions inspected for the bridge marginal are:

- `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
  `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`, SDR5--7;
- its matching audit `root_audit_actual_stein_dilation.md`,
  `50bf746595f4767f3edd423172babf6713d99673`;
- `root_all_dimensional_gaussian_tilt_clock.md`,
  `86fa7af3b306a4043b5df81885b1d35ffba045de`, GTC2--3;
- the actual mirror convention in the 19 November positive matrix note,
  `9f6b30714c5459e2fba91c0d312930702b77895d`, P1 and P14.

The source representation and its original-law attachment remain inputs.
The argument below uses precisely the fixed-parameter dilation marginal,
not a claim that an arbitrary elliptic bridge has that marginal.

## 2. Gaussian Fisher estimate for the generalized overlap

Fix k>0 and define Phi(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k).
Take any two finite latent measures of total mass M>0, observe their
centres through an independent common Gaussian of ACTUAL covariance 2C,
and write a_i(y) for the output densities, a=a0+a1, beta=a1/a.
Let L be an m by d matrix, D=L^T grad, and

    E_C=int Phi(a0,a1),
    I_C=int a c_k(beta)|D beta|^2,
    c_k(beta)=-d^2/dbeta^2 Phi(1-beta,beta)>0,
    kappa_C=||L^T(2C)^(-1)L||.

For positive populations set r=beta(1-beta) and
S=beta^k+(1-beta)^k. Direct differentiation gives

    phi_k(beta)=r/S^(1/k),
    c_k(beta)=(k+1)r^(k-1)/S^(2+1/k),
    c_k r^2/phi_k=(k+1)r^k/S^2 <=(k+1)/4.              (H1)

The upper bound is AM--GM, S^2>=4r^k. Let Xi be the directional Gaussian
score, which is centred Gaussian with covariance L^T(2C)^(-1)L before
conditioning. If s_i=E[Xi|Y,i], then D beta=r(s_1-s_0). Consequently

    I_C <=2 sum_i int a c_k r^2 E[|Xi|^2|Y,i].          (H2)

Under the total latent law normalized by M, put

    U=1_(i=0) c_k r^2/(1-beta)+1_(i=1)c_k r^2/beta.

Because phi_k<=min(beta,1-beta), (H1) gives
0<=U<=(k+1)/4 and M E U=2 int a c_k r^2<=(k+1)E_C/2.
The elementary weighted Gaussian moment bound therefore implies

    I_C <= C_(d,k) kappa_C E_C log(eM/E_C).             (H3)

For completeness, for 0<=V<=1 and a Gaussian score of covariance at
most kappa I, integrate
E[V 1_(|Xi|^2>t)]<=min(E V,C_d exp(-c_d t/kappa)).
This gives E[V|Xi|^2]<=C_d kappa E V log(e/E V).
Apply this to U divided by its fixed upper bound, and use the increasing
function x log(eM/x) on [0,M]. No independence of U and Xi is required.
Zero population and E_C=0 cases are obtained by the continuous limit.

## 3. Exact heat debit and mirror carrier

Fix C>0, Q>0, b>0 and C'=C+bQ L L^T. For the SAME fixed incoming
coloured measures, let

    Delta_heat=E_C'-E_C>=0,
    C_s=C+bQ(1-s)L L^T,
    kappa_s=||L^T(2C_s)^(-1)L||,
    W=integral_0^1 Q kappa_s ds.

Data processing makes E_(C+theta bQ LL^T) nondecreasing in theta.
The exact heat formula and (H3) give

    Delta_heat
      =bQ integral_0^1 I_(C+theta bQ LL^T) dtheta
      <=C_(d,k) b W E_C' log(eM/E_C').                  (H4)

All posterior changes are in the exact heat formula. If
L^T C^(-1)L=ell I, Woodbury gives the LITERAL identity

    W=(1/(2b))log(1+bQ ell).                           (H5)

For a general directional matrix the same formula holds with ell its
largest eigenvalue, since x/(1+c x) is increasing and the operator norm
selects that eigenvalue throughout. Thus (H4) also reads

    Delta_heat<=C_(d,k) log(1+bQ ell)
                                      E_C' log(eM/E_C'). (H6)

The factor 1/(2b) in W has not been erased. Equation (H4)'s b is the
ratio between the entrance heat amount and that mirror carrier.

## 4. The original dilation marginal supplies the common comparison

Condition on one original incoming history and its fixed exogenous mark
Q. At a frozen source row, the original variance transport produces
q_row in [c_- Q,c_+ Q]. The actual Stein dilation at fraction s has
density

    p_s(w)=(q_row s)^(-d/2) f(w/sqrt(q_row s)) gamma(w/sqrt(q_row s)),

where gamma is standard Gaussian and fixed 0<a_-<=f<=a_+.
This exact one-time marginal is SDR7. Its law is attached to the
ORIGINAL endpoint and may vary with the entire frozen original history.
The displayed bounds are structural and uniform across both populations.
At s=0 use the point mass at zero.

Comparing Gaussian densities gives, for s>0,

    p_s(w)>=c_dom gamma_(c_- Qs)(w),
    c_dom=a_- (c_-/c_+)^(d/2)>0,                       (H7)

where the Gaussian subscript here is ACTUAL covariance. This is a
dominating submeasure used only in the proof, not a changed physical row.

Let the two features be their literal incoming values, held fixed
through the bridge. Observe the actual bridge displacement L W_s
through the independent Gaussian with heat matrix C_s, preserving every
original row label. Denote the resulting overlap by E_old,s. The full
incoming reference mass M is unchanged. If

    0<b<=c_-/2,                                       (H8)

then (H7), monotonicity of Phi in its populations, homogeneity, and
Gaussian data processing give

    E_old,s>=c_dom E_(C+[b(1-s)+(c_-/2)s]Q LL^T)
             >=c_dom E_C'        for every 0<=s<=1.  (H9)

This argument is valid after arbitrary incoming-history mixtures.
Different original rows are allowed; the same deterministic lower
Gaussian in (H7) is the common subchannel. No coefficient label is
resampled, and no generic Gaussian transition estimate is invoked.

For h_M(x)=x log(eM/x), 0<=x<=M, (H9) implies
h_M(E_C')<=c_dom^(-1) h_M(E_old,s). If E_old,s/c_dom<=M, use monotonicity
and log(eM c_dom/E_old,s)<=log(eM/E_old,s). Otherwise use h_M(E_C')<=M
and h_M(E_old,s)>=E_old,s>c_dom M.

Combining this pointwise comparison with (H4) proves

    Delta_heat <= C_(d,k) b/c_dom
           integral_0^1 Q kappa_s E_old,s
                              log(eM/E_old,s) ds.      (H10)

This is the desired one-mark finite frame payment. It holds before any
mark or physical-time integration and retains all original current marks.

## 5. Native use and remaining gate

In the kinetic clock application set L=D_r, C=b Gamma_(t,r), with the
strictly future Gramian and its exact Palm convention. Equation (H10)
uses the SAME frozen-pre-feature current observation and literal
mirror carrier as the native history classifier, with Phi in place
of Brier. Therefore its all-mark/age integral is paid by that actual
history certificate. Tonelli applies to these nonnegative terms; no
future-conditioned source compensator is used.

Combined with the height convexity/frame inequality, (H10) removes a
separate square-root-capacity bound for that entrance. It does not remove
the history itself, prove original-bridge history small relative to
coarse overlap, or justify dropping physical/exterior faces. In particular
the right side is not a strict fraction of a generic Fisher integral.

The next concrete step is to combine (H10) with the direct endpoint
classifier for the actual arithmetic-height bridge, the generalized
matrix/source action and the signed physical height-generator identity.
That combination must preserve the same fixed original law, complete
receiver tails and ordered native limits. A final quantitative coarse
comparison is still a separate mathematical obligation.
