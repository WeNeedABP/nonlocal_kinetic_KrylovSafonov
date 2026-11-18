# Primary-source scope check, 18 November 2026

Status: source applicability check, not a new theorem. The unrestricted
nonlocal target remains open in this investigation.

## Hao–Zhang, arXiv:2609.15534v1

[Harnack estimates for nondivergence kinetic equations](https://arxiv.org/html/2609.15534v1),
14 September 2026. Inspected the operator (1.1), strong-solution
definition, Theorem 1.1 and the Section 2.1 conditional-matrix/Gaussian
regularization argument, including (2.14) and (2.17).

The theorem concerns a local second-order velocity diffusion with a
uniformly elliptic Borel matrix. Its solution class imposes local
integrability of the displayed first derivatives and velocity Hessian.
The proof preserves a matrix ellipticity inequality under conditional
averaging and Gaussian convolution, then uses the corresponding local
second-order equation. It does not state a theorem for arbitrary
mark-dependent stable rows. Transferring that exact matrix argument to
the repository operator would require a new proof. Inherited FIC also
precludes importing a blanket full-phase occupation-density conclusion.

## Loher–Mooney–Mouhot, arXiv:2610.03083v2

[Döblin–Fourier cancellation and kinetic Aleksandrov estimates](https://arxiv.org/abs/2610.03083v2),
7 October 2026. The primary abstract specifies second-order equations.
Its spatial Fourier branch assumes coefficients independent of
position; it also describes a separate autonomous scalar application.
No unrestricted nonlocal application is certified here.

The repository already contains NDF,
`0f184cb691962419934f90accfa723bed27e1a36`, for nonlocal finite-reset
Fourier cancellation under a position-independent common continuation
family. Recovering this result is not new progress. Replacing the
common continuation by two unrelated velocity laws is invalid; inherited
AVS even permits mutually singular velocity occupation laws.

## Auscher–Niebel, arXiv:2610.06214v2

[Existence and upper bounds of fundamental solutions to kinetic equations with rough non-local diffusion](https://arxiv.org/abs/2610.06214v2),
7 October 2026. The primary abstract describes symmetric nonlocal
diffusion and fundamental-solution upper bounds. Full-text retrieval
failed in this session. The exact kernel symmetry definition and all
theorem hypotheses therefore remain unverified here. In particular,
no application based solely on interpreting the abstract's word
“symmetric” has been made.

These checks identify scopes and missing interfaces; none resolves the
exact increment-even, arbitrarily phase-dependent kernel problem.
