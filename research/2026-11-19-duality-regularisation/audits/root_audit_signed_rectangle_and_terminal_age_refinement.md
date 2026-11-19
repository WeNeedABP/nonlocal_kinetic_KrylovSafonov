# Independent audit of the signed positive rectangle and terminal-age refinement

Date: 2026-11-19. Reviewer: root.
Status: NO_GAP_FOUND for the stated auxiliary/conditional results. This is written mathematical scrutiny, not formal verification and not a resolution of the target.

## Exact versions read

- Positive matrix Brier current: 9f6b30714c5459e2fba91c0d312930702b77895d, with the root reconstruction f567f3972a8b28f07617e2b52a4e7257bd70456c of its unchanged mathematical formulas.
- Signed rectangle: c3019458040517ac386910ddc28939904d3f36c8.
- Terminal-age refinement: 4756a47cfd8b93f1f3f12bdfa210636a7d77efc6.
- Characteristic square-root/source theorem: 56f9d01231e3a51fda00c6efa620b396ecaf9e06, reread in full for the source and bracket constants.

## 1. Local current and boundary orientation

The target is tau=t(u)+r and D=partial_u-b_0 partial_r. Thus D tau=0. Between marks, the current velocity is constant and dX=Vdt; both the forecast X+rV and the fixed-terminal future covariance are unchanged along D. At a current mark the original matrix action, minus observation anti-heat and the paid coherent current, has the lower bound

    partial_s E >= c lambda q F
             - C q kappa E log(e M_0/E) - C birth.

The literal Gaussian covariance is twice its heat matrix. Accordingly

    q kappa = q ell/[2(1+b q(1-s)ell)],
    int_0^1 q kappa ds = log(1+b q ell)/(2b).

I independently computed

    int int D E
       = age(T)-age(0)-coarse+fine.

Moving terms gives precisely R6:

    coarse + initial_age + c lambda Fisher
       <= fine + terminal_age + C history + C bracket.

In particular neither the initial age face nor the original diffusion Fisher has the adverse sign. This orientation differs from an upper Fisher estimate derived by solving an anti-heat identity for Fisher.

The revised c301 source correctly specifies that the clock is conditioned on, while the Gaussian sample remains unrevealed except through the noisy output. A new latent revelation contributes favorable conditional-variance birth only while the observer's sigma-field and its center/channel remain unchanged. Revealing that information to the observer itself can lower Bayes risk and is not covered by this favorable-birth statement.

The coherent bridge chain rule is a stated input to this conditional integration lemma. The proof does not replace its construction, nor does it create a source compensator conditional on the future clock.

## 2. Physical trace monotonicity

At a physical trace there is no unspent-current Gaussian covariance. Undoing the invertible shear sends the observation to Z_t plus a Gaussian with heat covariance

    b Sigma_(t,r),    Sigma_(t,r)=int_(0,r](-sI,I)^T(-sI,I) dS_(t+s).

For a fixed complete clock, Sigma_(t,R)-Sigma_(t,r) is positive semidefinite. The underlying current population with weights g_i(t) is fixed. Therefore its observation at R is a common Gaussian convolution of its observation at r, and homogeneous Brier risk increases. This proves T2. It does not assert monotonicity of pointwise conditional Fisher and would not be valid after discarding velocity from the observer.

C4 of the characteristic source theorem gives, for each i,

    E |sqrt(g_i(t+r))-sqrt(g_i(t))|^2
       <= E Delta A_i + c_0 r.

Summing i gives exactly the 2c_0r in T3. First taking conditional Jensen with the complete clock, then averaging back, then using this honest-source estimate proves T4. Observation contracts the population L1 distance and Brier has bounded first variations. Applying T4 at r and R and integrating gives

    age(t) <= R coarseRisk(t)+C R sqrt(a_R(t)).

This uses a common family at all lags, not a new law for each r.

## 3. Weighted integration and trace source

For psi=e^{-gamma t}, integration by parts contributes -psi'=gamma psi on the adverse side. Substitution of the preceding age bound consumes gamma R of the same coarse face. Thus T7 is valid for gamma R<1.

Nonnegative chronological Fubini gives

    int_0^T psi(t) E[A(t+R)-A(t)]dt
       <= R e^(gamma R) E int_0^(T+R) e^(-gamma s)dA(s).

Cauchy--Schwarz in the remaining trace term then gives

    E_trace <= C R^(3/2) sqrt(gamma e^(gamma R) K_A^psi+c_0).

At gamma=1/(2R), this is C R sqrt(K_A^psi+c_0 R). All powers of R and gamma match. The terminal tail is M_0 R e^(-gamma T)/4. The weighted bracket remains a separate actual source-window quantity; the note correctly does not count this trace bound as its payment.

## 4. Remaining obligations

These two lemmas remove a sign ambiguity and improve an unnecessary unconditional terminal O(R) loss. They do not make the whole right side of T7 smaller than the receiver-height lower bound for the same coarse observer. The real history, bracket, trace source, native exit costs and parameter dependence must still satisfy a strict inequality. The actual target horizon is T+R throughout. No capped-target replacement, receiver symmetry, full-phase adjoint density theorem or target counterexample has been inferred.
