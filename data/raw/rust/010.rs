pub struct RetryPolicy { pub attempts: usize }
impl RetryPolicy { pub fn should_retry(&self, completed: usize) -> bool { completed < self.attempts } }
