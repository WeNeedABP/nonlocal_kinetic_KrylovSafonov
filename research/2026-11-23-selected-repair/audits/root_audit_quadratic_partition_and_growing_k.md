# Independent audit of quadratic partition and growing-k interfaces

Date: 23 November 2026 UTC. Reviewer: /root.
Verdict: PASS within the stated mass, entropy, gradient and markwise scopes.

I read the complete exact sources:
- QPD37, challenge_quadratic_envelope_two_slot_partition_defect.md,
  940bf9fad8c1fad7d2a9632a85a98dfc6236024e.
- QGK37, challenge_quadratic_envelope_growing_penalty_entropy_and_receiver.md,
  e56ecee1e646895e9147c9474556c259ebbe94ff.
Both are in ../notes/. Their QSE/QSL/QER dependencies were independently
audited earlier in this run.

The QPD identity Q=(k+1)int sum v_i(v_i-s_i) follows by substituting
C_i=k s_i(v_i-s_i) into the original value. Since v_i<=v_i+s_i<=2v_i,
its attenuation bounds have the stated factors. The disjoint native
slots give 1-sum v_i^2<=2(1-v_0-v_1), and the test s=v/c gives
Q<=sum N_p(v_i)<=2M. Thus M-int sum s_i^2<=2G+4M/(k+1).

Convolving preserves the defect mass. For the reduced-base value,
A_i<=P_s and the derivative of x^(1-p)A_i^p is at most one for
x>=P_s. This proves the two-slot value loss at most twice the
defect. The posterior row identity is an exact decomposition
between P_s and P-P_s; multiplying its oscillation bound by P
proves D8. The source correctly forbids differentiating the value
comparison or inserting an unbounded Fisher/current weight.

For QGK, 1<=c<=2 and the previously checked exact QER entropy
formula make the native gray coefficient at most Ck. The function
x log(2eM/x) is increasing in its stated interval, giving G1
with a numerical constant. The entropy variational inequality for
the true Gaussian test |xi|^2/4 gives the full second moment G2,
including its pM term. Substitution into QER's implicit-source
gradient estimate gives G3, with its native derivative term retained.

At each true receiving point the exact scalar stationarity gives
theta/T=(pi_h/pi)^epsilon for pi=pi_s. With a=pi/2 and a_h<=k,
C(theta-T)_+<=epsilon a log(k/a). Conditional Holder gives
int a<=M, and the concavity of a log(k/a), with k>=1,
yields M(1+log k). This proves the all-receiver markwise bound,
including natural zero-price limits, without polynomial support
or native derivative assumptions.

The source restrictions are essential: these bounds neither transfer
an unbounded Euler weight through the small base defect nor supply a
small-mark factor for the markwise error. They therefore do not
establish the proposed enhanced stable-current reserve, pay the
raw-selector shadow multiplier, or settle the target.
