# Independent audit of the signed physical age-current cancellation

Date: 2026-11-03. Auditor: /root/communication.
Audited SAC: pairing_signed_age_current_physical_cancellation.md,
blob c60c838a3fcc6921a084ed092a3790d61366af6d.
Verdict: NO_GAP_FOUND in its stated physical-test and bounded-jump scope.
Neither old-chart normal mass nor a favorable receiving-log sign is proved.

## SAA1. Inputs actually reconstructed

SAC was read completely. FPE was reread completely, including its two-sided
product rule and POSTphase source convention. EMD was also read completely
to check which commutator is being estimated. LAC and PTC were previously
read in full and their relevant fixed-time/moment assertions were checked
again in this reconstruction.

Exact frozen sources:
FPE 2e4c173f72fdad9b71a21afb867c032fc7fa156b;
EMD 0aeedd662db594d75d37730eaaa9f16e66bfd946;
LAC e66b02c47e844a23d47258155a76a595dac243a4;
PTC b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

## SAA2. The primitive identity has the correct generator and source signs

For the independent pair let D=X-X', W=V-V' and
K_e(D)=GaussianCDF(D/(sqrt(2)e))-1/2. Since positions are continuous,

    dK_e(D)=kappa_e(D) W dt.

Velocity jumps do not change K_e. Consequently

    G_pair(K_e F)=kappa_e(D)W F+K_e G_pair F.

There is no additional jump cross term with K_e. The positive phase
population nu and conservative partner mu have pair source
q tensor_t mu; swapping their roles gives mu tensor_t q. Subtracting the
two equations yields exactly SAC6 with endpoint minus generator minus
source on its right side.

In the actual FPE proof this product is interpreted by the forward/backward
partition formula. The reverse term samples the test at the physical
RIGHT state. Any simultaneous jump effect is already included there.
The independent partner can be integrated at its deterministic-time law
mu_t even when q has source-time atoms or other singular time components.
The atom must not be replaced by a prephase test or by a source-Palm
posterior.

The linear velocity growth from kinetic differentiation of F is paid by
SAC3. For the age application the polynomial moment argument in SAA5
justifies the required cutoff removals.

## SAA3. Source-near-diagonal payment and the signed limit

The difference K_e-K_r is bounded on |D|<=r and has a Gaussian tail on
successive annuli outside that interval. The fixed-time concentration
bound for the INDEPENDENT partner gives

    sup_(t,x) integral |K_e(x-x')-K_r(x-x')|dmu_t
                                                <=C r^beta.

Thus it is legitimate to test this bound against the entire positive
variation |q|, including its actual receiving positions. A
time-collapsed occupation bound would not have sufficed.

Endpoint and ordinary generator differences cost M, while the source
difference costs Q r^beta. The broad-width direct estimate costs M/r.
These reconstruct SAC8--9. The bound remains signed; replacing
W(B-B') by |W||B-B'| is not justified.

At fixed h, the independent partner excludes D=0 for the endpoint,
ordinary product and source product measures. Dominated convergence in
the bounded-primitive identity therefore gives the canonical e->0 signed
limit for every fixed admitted physical test.

## SAA4. Exact threshold algebra and the moving test F_e

Direct multiplication gives

    N_mu h_nu-N_nu h_mu
       =E_posterior[W(B-B')chi'(-psi(v),1)] rho_mu^2.

Exchanging the two copies and averaging produces the exact factor 1/2
and vector in SAC10. This is the antisymmetric difference, not the
previously paid symmetric sum.

Integrating a fixed compact threshold test first removes its indicators.
For example a velocity derivative of
integral_(v)^infinity Phi(t,x,r)dr is -Phi(t,x,v), and the next derivative
is -partial_r Phi(t,x,v). The bounded arctan derivatives therefore make
the needed pure second-velocity derivatives depend only on the stated
C1 physical-test norm. The Gaussian product identity gives precisely
kappa_e(D) times convolution in the pair midpoint.

SAC correctly keeps the SAME F_e when comparing widths e and r.
For completeness, the canonical commutator limit with this moving F_e
can be obtained as follows. At each fixed h, F_e converges to F_Phi
uniformly in the finite collection of seminorms used by the endpoint,
generator and source terms; C1 compact tests have the needed uniform
continuity. Apply the bounded-primitive identity to F_e-F_Phi.
Its bound is o_e(1)(M+Q), with h fixed. This pays the moving-test passage
without estimating an absolute near-diagonal crossing integral.

## SAA5. The weighted velocity moment does not lose a factor c

The asserted uniform moment is material. Conditional Jensen, with V_t
measurable at the phase, gives

    E[(1+|V_t|)psi(a_h)]
             <=E[(1+|V_t|)psi(T_h)].

Since T_h<=c N_T,

    psi(T_h)<=T_h[log(1+c)+log(1+N_T)].

For an actual source time tau<=t, the bounded-jump conditional velocity
moment and the deterministic Poisson future-count moment give, by
Cauchy--Schwarz and then an elementary product bound,

    E[(1+|V_t|)log(1+N_T)|F_tau]
             <=C[1+|V_tau|^2+N_tau^2].

The bounded actual source mark writes V_tau and N_tau as their PREvalues
plus a bounded mark and one. Predictable compensation then estimates the
exponentially weighted sum by

    C lambda c integral_0^t exp[-c(t-s)]ds<=C.

The term with log(1+c) has the same calculation without the count
logarithm. Division by L_c pays that remaining factor. The original
PREstate moments are uniform because the initial phase is bounded and
the row has bounded jumps. Higher fixed polynomial velocity moments are
handled by the same conditional-moment calculation, so the cutoff
justification is available.

No source receiving posterior is replaced by a+c in this proof. Only
the ACTUAL count and the actual source mark enter the estimate.

## SAA6. Rate, a useful corollary, and the retained limitation

LAC gives Q<=C/h after division by L_c, and SAA5 makes M structural.
Thus

    |h <C_h,Phi>|
          <=C ||Phi||_C1 [h/r+h+r^beta].

The choice r=h^(1/(1+beta)) proves the stated rate. Observation is removed
at EACH fixed h, as required.

An immediate additional consequence is worth recording. Let C_h^raw
be the same commutator built with the UNNORMALIZED population
(1+psi(a_h))mu. Since the pair commutator is linear in that population,

    C_h^raw=L_c C_h,
    |h <C_h^raw,Phi>|
       <=C ||Phi||_C1 L_c h^(beta/(1+beta)) ->0.       (SAA1)

The harmless conservative constant part has zero antisymmetric
commutator anyway. Thus the physical signed cancellation is strong
enough to absorb the logarithmic normalization. This corollary does not
upgrade its test class.

A chart pullback can have unbounded physical derivatives. Neither SAC
nor SAA1 supplies uniform total variation or a bound on those pullback
derivatives. In particular one cannot reverse the observation/age order,
identify a new normal old-chart lift, or derive the scalar receiving-log
entropy gate just from this physical negative-norm convergence.

The optional APT symmetric-cross consequence is explicitly conditional
on the SAME bounded-jump model and its hypotheses; its h-normalized
summation arithmetic is correct. It is not an unannounced import of a
full-tail FPE result.
