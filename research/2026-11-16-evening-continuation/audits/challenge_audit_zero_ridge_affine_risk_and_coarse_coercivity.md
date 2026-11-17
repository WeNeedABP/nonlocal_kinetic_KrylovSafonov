# Independent audit: actual zero-ridge affine risk and coarse coercivity

Date: 2026-11-17 UTC. Auditor: /root/challenge_geometry.
Candidate: ZAF26 version 2, exact blob
d2c5c15fb8a85feff665ae64adb598835bb55ad9.
Intended candidate path:
notes/native_zero_ridge_affine_risk_and_actual_coarse_coercivity.md.

Verdict: **NO_GAP_FOUND** in the fixed-positive-observation-scale
zero-ridge ledger, complete physical sector, exact residual transport
and original-bit coarse-risk bound.

I read the complete v1 candidate and the exact v2 changes, and
independently reconstructed the assertions below. Exact text comparison
shows that v2 only makes 0<=U<=1 explicit, clarifies that the optional
NVR limit sends BOTH penalty parameters to zero, and updates the
header/version footer. The direct proof and all mathematical results
are otherwise unchanged. The two clarifications were suggested by
this auditor and are disclosed rather than portrayed as independent
discoveries. Preserve v1 51a517d86d991baa83b906d04fffd87f8e8bebbe.

MAL26 v2, NVR26 and NML were previously read completely and separately
audited in their relevant scopes by this auditor. MAL supplies the
actual all-output lower floor; NVR supplies the full-natural sector;
NML supplies actual moments. None is substituted by a generic
snapshot assumption.

## 1. Fixed-scale affine projection is legitimate

At the fixed positive Student width epsilon, MAL gives
Sigma(y)>=kappa_epsilon Id at every output. Conditional second
moments are finite because the observation kernel is bounded and
the actual second moment is finite. The conditional covariance c
and hence b=Sigma^(-1)c are therefore defined everywhere.

The affine predictor is exactly the conditional L2 projection:
E_y e=0 and E_y(eA)=0. Its squared coefficient in the covariance
metric satisfies b^T Sigma b<=Var_y U<=1/4, using the explicitly
stated native normalization 0<=U<=1. Thus |b|<=C kappa_epsilon^(-1/2).
An unbounded conditional intercept is not itself an integrability
defect: the complete predictor has E F^2<=E U^2 by orthogonal
projection.

To verify the derivative bounds directly, let
s_j=partial_j log K(y-X)-E_y partial_j log K(y-X).
The centered Student score is bounded by C/epsilon. Then

    partial_j Sigma=E_y[A tensor A s_j],
    partial_j c=E_y[(U-u) A s_j].

The derivatives of the conditional means cancel because their
centered first moments vanish. In covariance-normalized coordinates,
the first matrix has operator norm at most C/epsilon. Cauchy--Schwarz
gives |Sigma^(-1/2)partial_j c|<=C/epsilon. Differentiating
b=Sigma^(-1)c and using b^T Sigma b<=1/4 yields ZAF4.
The conditional mean derivative has the displayed bound from
E_y[A s_j]. No coefficient derivative enters any of these identities.

At fixed epsilon and kappa_epsilon, |e| is bounded by a constant
times 1+|A|. The displayed transport fluxes therefore use at most
third centered velocity moments. Conditional Jensen reduces them
to the actual third moment. The p_0>3 premise supplies domination
and uniform tail removal. Complete velocity-jump terms use the
second moment, actual W_U, and NVR's full-tail bounds for L_Q V
and Gamma_Q V. Localize first; the stated moment bounds remove
the cutoffs. This is a fixed-scale argument, not a uniform
epsilon-to-zero passage.

The optional two-parameter NVR limit is also consistent with these
bounds: MAL's kappa_epsilon is held positive while both the covariance
penalty and Euclidean ridge decrease. The direct envelope proof below
does not depend on taking that limit.

## 2. Complete reverse collision and constants

For frozen current affine coefficients a,b and a harmonic target U,
the reverse collision envelope is

    2E[e L_Q F]-E Gamma_Q(U-F).

Since the observation uses only X and the static independent noise,
a velocity jump leaves the output unchanged. Thus L_Q F=b.L_Q V
and the carré expansion is exactly

    C_U=2E[e b.L_Q V]-W_U
          +2E[b.Gamma_Q(U,V)]-E[b^T Gamma_Q(V)b].

Every natural mark and the canonical drift are included. Optimizer
time derivatives vanish by the conditional normal equations; no
derivative of an approximate optimizer is suppressed.

Put D=b^T Gamma_Q(V)b. The directional sector gives
|b.L_Q V|<=sqrt(C_L D). Therefore

    2|e b.L_Q V| <= (1/4)D+4 C_L e^2.

The full carré Cauchy--Schwarz inequality gives

    2|b.Gamma_Q(U,V)| <= (1/2)D+2 Gamma_Q U.

Combining these with the negative D and -W_U proves exactly

    C_U<=4 C_L R_U+W_U-(1/4)E D.

The coefficient is independent of the observation width and the
ridge because E e^2 is the ACTUAL affine risk, not a comparison to
a different raw risk. The negative term is retained.

For an immutable original bit the physical jump work and mixed
work are zero. Applying Young with coefficient 1/2 to the remaining
drift term gives

    C_I<=2 C_L R_I-(1/2)E D.

These signs and constants in ZAF6--7 are correct. They use ordinary
actual work, not an instantaneous fresh-receiver trace.

## 3. Exact zero-penalty transport

The reverse transport envelope is
2E[e V.grad_y(a+b.V)]. The coefficient of grad a vanishes because
E_y(eV)=0. In the remaining term, expand V=A+vbar:

    E_y[e V_j V_i]=E_y[e A_j A_i].

All terms containing one or two factors of vbar vanish by
E_y e=E_y(eA)=0. This proves precisely

    T_U=2 int m H_(j,i) partial_j b_i,
    H_(j,i)=E_y[e A_j A_i].

There is no missing mean-gradient term at zero penalty/ridge.
Such a term does exist at positive ridge; the source correctly
does not transfer the cancellation to that different setting.

The full ordinary identity is consequently -dR_U/dt=T_U+C_U.
The third-pressure current has no sign, and ZAF supplies no
uniform small-epsilon bound for it. This residual is correctly
retained as the unresolved transport obligation.

## 4. Original-bit rank-one formula and coarse lower bound

For original immutable I with posterior probability p, put
r=p(1-p), D=vbar_1-vbar_0 and
W=(1-p)Sigma_0+p Sigma_1. The homogeneous MAL color theorem
gives W>=kappa_epsilon Id without a lower bound on total color
mass. The exact conditional moment identities are

    Sigma=W+r D tensor D,     c=rD.

Rank-one inversion gives

    c^T Sigma^(-1)c=r^2 D^T W^(-1)D/
                              [1+r D^T W^(-1)D].

Subtracting it from r yields ZAF9 exactly. Since
D^T W^(-1)D<=|D|^2/kappa_epsilon, the displayed lower bound follows.
For posterior p=0 or1 both risks vanish, as stated.

For the integrated estimate, apply Cauchy--Schwarz to the measure
m r dy:

    int m kappa r/(kappa+r|D|^2)
       >=kappa B_I^2/[kappa B_I+int m r^2|D|^2].

The total covariance decomposition implies r|D|^2<=tr Sigma.
As r<=1/4,

    int m r^2|D|^2 <= (1/4)int m tr Sigma <= M_2/4.

This proves the exact denominator in ZAF10. A positive scalar coarse
face at one fixed positive width, together with bounded actual M_2,
therefore gives a positive zero-penalty affine coarse face.
The estimate is nonlinear in the scalar risk and its coefficient
still depends on kappa_epsilon. It is not a uniform linear risk
comparison as epsilon vanishes.

The SAME-prior orthogonal projection is a contraction in L2, so
the difference of residual norms is bounded by ||U-G||_2.
This proves ZAF11. For native U and I, boundedness makes the
squared fidelity no larger than the L1 fidelity. The fine upper
bound follows because the scalar output predictor is contained
in the affine feature space. These transfers are valid only for
the same raw-position observation and timing whose faces were
actually established; the candidate retains that condition.

## 5. Product birth and the literal source

At a genuine eta-product birth, fresh V is independent of
(I,X,Y). Hence Cov(I,V|Y)=0 exactly, and the optimal affine
predictor for I is the scalar posterior. This proves ZAF12
without changing the actual parent X law or its birth record.

For an additional renewal term (B-nu)/h, freeze the current target
field and current optimizer. The reverse source envelope is

    [R_nu-E_B(U-F_nu)^2]/h.

Where the displayed source quantities are legal, in particular
F_nu is square integrable under the incoming B prior, orthogonality
of F_B gives

    E_B(U-F_nu)^2=R_B+E_B(F_nu-F_B)^2.

Thus ZAF13 is exact, with a nonpositive refit term and an unsigned
difference R_nu-R_B. A fixed current-law covariance floor does not
automatically prove legality under every possible source prior;
the candidate correctly scopes the identity to laws for which
these quantities exist. It also does not assign MAL's buffered
ordinary-law floor to an arbitrary recent mixture.

The parent and incoming priors remain distinct. Product-birth
scalar risk does not replace the recent current risk, and no
source sign or native overlap follows from this identity alone.

## 6. Exact scope and conclusion

The proof provides actual zero-ridge access at fixed positive blur,
a width-independent complete physical collision clock, and a
quantitative nonlinear affine coarse-face bound for original bits.
It retains the full third-pressure transport and literal source
obligations, rather than paying either by the covariance floor.

The first-moment/second-moment natural tails, all receiving marks,
fixed dimension-rebuild condition, positive elapsed-time buffer,
same-prior value transfer, and before-reward harmonicity are all
kept. No exact-X conditional identification or unsmoothed overlap
is claimed.

Final verdict: NO_GAP_FOUND for ZAF26 v2. No further correction is
requested. The direct proof is independent of the optional singular
penalty limit; the v2 clarifications accurately make its conventions
explicit.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.
