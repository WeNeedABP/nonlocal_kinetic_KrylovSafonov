# Independent audit of the polynomial gray penalty and cap-contrast reserve

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Target: PQP37, `notes/root_polynomial_gray_penalty_for_quadratic_risk.md`.
Exact target Git blob: `8d866f346c830f9076802b04af054106f4930afb`.
Status: **NO_GAP_FOUND** in the auxiliary polynomial-penalty, endpoint
comparison and complete QRC consequence stated there. This is a written
independent reconstruction, not a formal verification or a target proof.

The complete target source was read, together with QRC37
(`6087ed009d4a9b09f7e37628c709143ababd3f6b`), ACP37
(`b05326efae305434232da62cc60ed8a8ceca355e`) and PMI37
(`68cb258ad218967e85a6f72472db5ad08a960540`). The PGC35 actual-law
source `d51f6af0382a6a33828fdc439d07c9addbe04fd8` and its source ledger
were read earlier in this run. PMI's exact version was independently
audited in `potential_audit_student_potential_mark_increments.md`,
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`.

## 1. Constant reference and the full gray identity

The choice A=H+u_0 is genuinely constant. With 0<=f_i<=H and
0<=u(t)<=u_0, both affine features a_i=1-(f_i+u)/A are nonnegative
at every true receiving phase, including the inactive cap. The latter
has a_i=(u_0-u)/A, which can vanish but never becomes negative.

At a source with caps D,H, expanding the numerator of
`1+(u_0/A)^2-a_0^2-a_1^2` gives exactly

    2A(D+u)-(D+u)^2+2u_0u-u^2.

The first pair of terms lies between A(D+u) and 2A(D+u), and the
second pair is nonnegative and at most 2u_0u. This proves P4--P5
with the displayed constants. The actual gray expectation is O(1/H)
for H>=u_0 by the original unscaled D ledger and the bounded buffer.
No wrong-color cap of size H is inserted into that expectation.

The shifted exponential deficit splits exactly as stated in P6--P7.
Using u/H<=1, D/H<=1 and the fixed B gives both comparisons with
(D+u)/H. Thus the polynomial gray penalty is uniformly comparable
to the OLD exponential gray penalty. The native endpoint transfer
uses QRC's comparison of quadratic risk with that old exponential
Jensen gap; it does not apply an exponential ratio-band estimate to
the new polynomial features, which may vanish. Structural changes
of R suffice for the stated coarse/fine transfer.

## 2. Actual source and every receiving square

The buffer identity u'=-(C+2eta), together with the original source
constraint A_q f_i+delta J_i<=C+eta, gives
`A_q(f_i+u)+delta J_i<=-eta`. Therefore
`A_q a_i>= (eta+delta J_i)/A`.

The full jump identity

    A_q(a_i^2)=2a_i A_q a_i+int q(w)(Delta_w a_i)^2nu(dw)

has no discarded tail or material derivative. Nonnegativity of a_i
gives the favorable source term in P8--P9. The deterministic baseline
c_* is fixed, so it contributes no hidden derivative.

For each mark separately,

    (Delta f_0)^2+(Delta f_1)^2
       >=[(Delta f_1)-(Delta f_0)]^2/2
       =2H^2(Delta xi)^2.

This proves the full action reserve `c_H R Gamma_q(xi)`, with
`c_H=2H^2/(H+u_0)^2>=1/2`. It is not inferred from a paired height
curvature and does not use a logarithmic feature derivative.

## 3. The complete QRC consequence and its limit

QRC's exact risk current depends on xi and the actual observation
kernel, not on which gray penalty is added. Its source term is bounded
by twice the actual expectation of |A_q xi|; the integrated O(1/H)
bound remains the ACP bound. Its mixed physical field term contains
the literal receiving increment Delta(Kw), as required by PMI.

Allocate one half of the new reserve to that mixed term. Young's
inequality and the full radial identity
`int min(kappa^2|w|^2,1)nu(dw)=C kappa^sigma` give the debit
C/[R(T-t)], with a constant uniform in H>=u_0. The remaining half,
the exact actual-copy adaptation square, the nonnegative receiving
square and the favorable polynomial source terms are all present
in P11. No action is spent twice in that displayed inequality.

The separate constant-floor identity QRC Q22 can use a separately
declared part of this reserve, exactly as the target warns. It cannot
be appended after reusing the same physical floor or energy.

The surviving kernel loss in P11 is order one. Neither the stronger
polynomial action nor its constant baseline makes that loss contain
Delta xi. The target correctly leaves the kernel/potential cross and
full-current closure open. It also correctly requires a new matching
selector if raw optimality for this changed penalty is later invoked.
